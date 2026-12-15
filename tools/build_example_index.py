#!/usr/bin/env python3
"""Generate or verify references/example-index.md from bundled *-examples.md files.

Parses every XML block inside the merged ``references/*-examples.md`` files
(either from an extracted release directory via ``--examples-dir`` or built
in-memory from ``morpheus/references/<Category>/*.xml``) and emits a
deterministic per-model summary table plus a reverse plugin/mechanism lookup.
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Mapping
from xml.etree import ElementTree as ET

REPO_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_OUTPUT = REPO_ROOT / "morpheus" / "references" / "example-index.md"

CATEGORY_FILES: tuple[tuple[str, str], ...] = (
    ("CPM", "cpm-examples.md"),
    ("PDE", "pde-examples.md"),
    ("ODE", "ode-examples.md"),
    ("Multiscale", "multiscale-examples.md"),
    ("Miscellaneous", "miscellaneous-examples.md"),
)

# High-signal MorpheusML plugins and mechanisms shown in the per-model table.
TABLE_PLUGINS: tuple[str, ...] = (
    "CPM",
    "VolumeConstraint",
    "SurfaceConstraint",
    "LengthConstraint",
    "ConnectivityConstraint",
    "InterfaceConstraint",
    "MechanicalLink",
    "FreezeMotion",
    "Contact",
    "HomophilicAdhesion",
    "HeterophilicAdhesion",
    "AddOnAdhesion",
    "AddonAdhesion",
    "AnisotropicAdhesion",
    "DirectedMotion",
    "PersistentMotion",
    "Chemotaxis",
    "Haptotaxis",
    "Protrusion",
    "SurfaceMotion",
    "CellDivision",
    "CellDeath",
    "ChangeCellType",
    "AddCell",
    "RemoveCells",
    "Field",
    "Diffusion",
    "VectorField",
    "MembraneProperty",
    "DiffEqn",
    "Rule",
    "VectorRule",
    "Equation",
    "VectorEquation",
    "Event",
    "Function",
    "DelayProperty",
    "DelayVariable",
    "NeighborhoodReporter",
    "NeighborhoodVectorReporter",
    "Mapper",
    "VectorMapper",
    "MotilityReporter",
    "Domain",
    "NodeLength",
    "HistogramLogger",
    "TiffPlotter",
    "VtkPlotter",
    "MembraneLogger",
    "ContactLogger",
    "CellTracker",
    "ClusteringTracker",
    "DisplacementTracker",
)
TABLE_PLUGIN_SET = frozenset(TABLE_PLUGINS)

# Additional structural/initializer/analysis constructs indexed in the reverse lookup.
LOOKUP_EXTRA_PLUGINS: frozenset[str] = frozenset(
    {
        "BoundaryValue",
        "CellArrows",
        "CellLabels",
        "Gnuplotter",
        "InitCellLattice",
        "InitCellObjects",
        "InitCircle",
        "InitDistribute",
        "InitHexLattice",
        "InitPoissonDisc",
        "InitProperty",
        "InitRectangle",
        "InitVectorProperty",
        "InitVoronoi",
        "Logger",
        "MembraneLattice",
        "SurfacePlot",
        "System",
        "TIFFReader",
        "CSVReader",
    }
)
LOOKUP_PLUGIN_SET = TABLE_PLUGIN_SET | LOOKUP_EXTRA_PLUGINS

SECTION_PATTERN = re.compile(
    r"^##\s+(?P<name>[^\r\n]+)\r?\n+```xml\r?\n(?P<xml>.*?)\r?\n```",
    re.MULTILINE | re.DOTALL,
)


@dataclass(frozen=True)
class IndexedModel:
    category: str
    filename: str
    name: str
    dim: str
    lattice: str
    version: str
    table_plugins: tuple[str, ...]
    lookup_plugins: tuple[str, ...]


def parse_examples_markdown(markdown_text: str) -> list[tuple[str, str]]:
    """Extract ``(model_name, xml_text)`` pairs from a merged ``*-examples.md`` file."""
    return [
        (match.group("name").strip(), match.group("xml").strip())
        for match in SECTION_PATTERN.finditer(markdown_text)
    ]


def _is_zero_extent(token: str) -> bool:
    cleaned = token.strip()
    if not cleaned:
        return True
    try:
        return float(cleaned) == 0.0
    except ValueError:
        return False


def infer_dimension(lattice_class: str, size_value: str) -> str:
    cls = lattice_class.strip().lower()
    if cls == "linear":
        return "1D"
    if cls == "cubic":
        return "3D"
    tokens = [tok for tok in re.split(r"[\s,]+", size_value.strip()) if tok]
    if len(tokens) >= 3 and not _is_zero_extent(tokens[2]):
        return "3D"
    if len(tokens) >= 2 and not _is_zero_extent(tokens[1]):
        return "2D"
    if cls in {"square", "hexagonal"}:
        return "2D"
    return "1D"


def index_xml_block(category: str, filename: str, name: str, xml_text: str) -> IndexedModel:
    root = ET.fromstring(xml_text)
    version = root.attrib.get("version", "?").strip() or "?"

    lattice_el = root.find("Space/Lattice")
    lattice_class = (
        lattice_el.attrib.get("class", "?").strip() if lattice_el is not None else "?"
    )
    size_el = lattice_el.find("Size") if lattice_el is not None else None
    size_value = size_el.attrib.get("value", "") if size_el is not None else ""
    dim = infer_dimension(lattice_class, size_value)

    present_tags = {elem.tag for elem in root.iter()}
    # Only record Diffusion when at least one non-zero diffusion rate or well-mixed flag exists.
    has_active_diffusion = False
    for diff in root.iter("Diffusion"):
        if diff.attrib.get("well-mixed", "").strip().lower() == "true":
            has_active_diffusion = True
            break
        rate = diff.attrib.get("rate", "").strip()
        if rate and not _is_zero_extent(rate):
            has_active_diffusion = True
            break
    if not has_active_diffusion:
        present_tags.discard("Diffusion")

    table_plugins = tuple(tag for tag in TABLE_PLUGINS if tag in present_tags)
    lookup_plugins = tuple(sorted(present_tags & LOOKUP_PLUGIN_SET))
    return IndexedModel(
        category=category,
        filename=filename,
        name=name,
        dim=dim,
        lattice=lattice_class,
        version=version,
        table_plugins=table_plugins,
        lookup_plugins=lookup_plugins,
    )


def render_example_index(markdown_by_filename: Mapping[str, str]) -> str:
    models: list[IndexedModel] = []
    for category, filename in CATEGORY_FILES:
        text = markdown_by_filename.get(filename)
        if not text:
            continue
        blocks = parse_examples_markdown(text)
        for name, xml_text in blocks:
            models.append(index_xml_block(category, filename, name, xml_text))

    by_plugin: dict[str, list[IndexedModel]] = defaultdict(list)
    for model in models:
        for plugin in model.lookup_plugins:
            by_plugin[plugin].append(model)

    lines: list[str] = [
        "# Bundled Example Index",
        "",
        f"Deterministic cross-file index of all {len(models)} bundled MorpheusML v4 examples across `references/*-examples.md`.",
        "Use this index to find the closest starting example by dimension, lattice, or plugin before opening a full category file.",
        "",
        "Jump to a model after picking it here:",
        "",
        '```bash',
        'grep -n "^## <ModelName>" references/<category>-examples.md',
        '```',
        "",
        "## Models",
        "",
        "| Category | Model | Dim | Lattice | Ver | Key Plugins / Mechanisms |",
        "| --- | --- | --- | --- | --- | --- |",
    ]
    for model in models:
        plugins = ", ".join(f"`{tag}`" for tag in model.table_plugins) if model.table_plugins else "—"
        lines.append(
            f"| `{model.category}` | `{model.name}` | {model.dim} | `{model.lattice}` | v{model.version} | {plugins} |"
        )

    lines.extend(
        [
            "",
            "## Plugin & Mechanism Lookup",
            "",
            "| Plugin / Mechanism | Examples (`Category/Model`) |",
            "| --- | --- |",
        ]
    )
    for plugin in sorted(by_plugin):
        refs = ", ".join(f"`{m.category}/{m.name}`" for m in by_plugin[plugin])
        lines.append(f"| `{plugin}` | {refs} |")

    return "\n".join(lines) + "\n"


def load_markdown_from_repo(repo_root: Path = REPO_ROOT) -> dict[str, str]:
    """Generate the merged ``*-examples.md`` texts in memory from tracked XMLs."""
    if str(repo_root) not in sys.path:
        sys.path.insert(0, str(repo_root))
    import build_release

    original_skill_dir = build_release.SKILL_DIR
    try:
        build_release.SKILL_DIR = repo_root / "morpheus"
        result: dict[str, str] = {}
        for category, title in build_release.CATEGORIES.items():
            markdown = build_release.merge_category_to_markdown(category, title)
            if markdown:
                result[f"{category.lower()}-examples.md"] = markdown
        return result
    finally:
        build_release.SKILL_DIR = original_skill_dir


def load_markdown_from_dir(examples_dir: Path) -> dict[str, str]:
    result: dict[str, str] = {}
    for _, filename in CATEGORY_FILES:
        path = examples_dir / filename
        if path.is_file():
            result[filename] = path.read_text(encoding="utf-8")
    return result


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--examples-dir",
        type=Path,
        default=None,
        help="Directory containing merged *-examples.md files (defaults to building from morpheus/references/<Category>/*.xml)",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT,
        help="Path to write or verify example-index.md",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Verify --output matches the deterministically generated index without modifying it",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    markdown_map = (
        load_markdown_from_dir(args.examples_dir)
        if args.examples_dir is not None
        else load_markdown_from_repo(REPO_ROOT)
    )
    if not markdown_map:
        raise SystemExit("Error: no *-examples.md sources found.")

    rendered = render_example_index(markdown_map)
    if args.check:
        if not args.output.is_file():
            raise SystemExit(f"Error: {args.output} does not exist. Run tools/build_example_index.py.")
        actual = args.output.read_text(encoding="utf-8")
        if actual != rendered:
            raise SystemExit(
                f"Error: {args.output} is out of sync with bundled examples. "
                "Run `python3 tools/build_example_index.py` to regenerate it."
            )
        print(f"OK: {args.output} is synchronized with bundled examples.")
        return

    args.output.write_text(rendered, encoding="utf-8")
    print(f"Wrote {args.output}")


if __name__ == "__main__":
    main()
