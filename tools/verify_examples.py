#!/usr/bin/env python3
"""Automated verification suite for bundled Morpheus skill examples and index.

Checks:
1. Every tracked XML model under ``morpheus/references/<Category>/*.xml`` is
   well-formed XML with ``<MorpheusModel version="4">`` and required sections
   (``Description``, ``Space``, ``Time``, ``Analysis``).
2. ``morpheus/references/example-index.md`` matches the deterministic output of
   ``tools/build_example_index.py`` parsed from the merged ``*-examples.md`` files.
3. Every bundled example parses and runs cleanly in the installed Morpheus CLI
   without stderr errors (with ``assets/`` linked in the working directory).
   Pass ``--skip-cli`` in environments without a local ``morpheus`` binary.
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from xml.etree import ElementTree as ET

REPO_ROOT = Path(__file__).resolve().parent.parent
REFERENCES_DIR = REPO_ROOT / "morpheus" / "references"
ASSETS_DIR = REPO_ROOT / "morpheus" / "assets"
INDEX_PATH = REFERENCES_DIR / "example-index.md"
REQUIRED_SECTIONS = ("Description", "Space", "Time", "Analysis")

if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from tools.build_example_index import (  # noqa: E402
    CATEGORY_FILES,
    load_markdown_from_repo,
    parse_examples_markdown,
    render_example_index,
)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--morpheus-bin",
        default="morpheus",
        help="Morpheus executable name or path (default: morpheus)",
    )
    parser.add_argument(
        "--timeout",
        type=float,
        default=6.0,
        help="Seconds to run each example in Morpheus CLI before accepting healthy progress (default: 6.0)",
    )
    parser.add_argument(
        "--workers",
        type=int,
        default=6,
        help="Parallel CLI workers (default: 6)",
    )
    parser.add_argument(
        "--skip-cli",
        action="store_true",
        help="Skip executing examples with the Morpheus CLI (static XML + index checks only)",
    )
    return parser.parse_args()


def check_static_xml_and_index() -> list[tuple[str, str, str]]:
    markdown_map = load_markdown_from_repo(REPO_ROOT)
    expected_index = render_example_index(markdown_map)
    if not INDEX_PATH.is_file():
        raise SystemExit(f"Missing {INDEX_PATH}; run `python3 tools/build_example_index.py`.")
    actual_index = INDEX_PATH.read_text(encoding="utf-8")
    if actual_index != expected_index:
        raise SystemExit(
            f"{INDEX_PATH} is out of sync with bundled examples; "
            "run `python3 tools/build_example_index.py`."
        )

    models: list[tuple[str, str, str]] = []
    errors: list[str] = []
    for category, filename in CATEGORY_FILES:
        md = markdown_map.get(filename)
        if not md:
            errors.append(f"Missing merged category markdown: {filename}")
            continue
        blocks = parse_examples_markdown(md)
        if not blocks:
            errors.append(f"No XML blocks parsed from {filename}")
            continue
        for name, xml_text in blocks:
            label = f"{category}/{name}"
            try:
                root = ET.fromstring(xml_text)
            except ET.ParseError as exc:
                errors.append(f"{label}: invalid XML ({exc})")
                continue
            if root.tag != "MorpheusModel":
                errors.append(f"{label}: root tag is {root.tag!r}, expected 'MorpheusModel'")
            if root.attrib.get("version") != "4":
                errors.append(f"{label}: version is {root.attrib.get('version')!r}, expected '4'")
            for section in REQUIRED_SECTIONS:
                if root.find(section) is None:
                    errors.append(f"{label}: missing required <{section}> section")
            models.append((category, name, xml_text))

    if errors:
        raise SystemExit("Static XML verification failed:\n  - " + "\n  - ".join(errors))

    print(f"Static XML + index check passed ({len(models)} models, all MorpheusML v4).")
    return models


def run_one_example(
    item: tuple[str, str, str], morpheus_bin: str, timeout: float
) -> tuple[str, bool, str]:
    category, name, xml_text = item
    label = f"{category}/{name}"
    with tempfile.TemporaryDirectory(prefix=f"morpheus_verify_{name}_") as tmp:
        tmp_path = Path(tmp)
        if ASSETS_DIR.is_dir():
            (tmp_path / "assets").symlink_to(ASSETS_DIR)
        model_path = tmp_path / f"{name}.xml"
        model_path.write_text(xml_text, encoding="utf-8")
        outdir = tmp_path / "out"
        outdir.mkdir()

        try:
            proc = subprocess.run(
                [morpheus_bin, "-f", str(model_path), "--outdir", str(outdir), "--num-threads", "1"],
                cwd=str(tmp_path),
                capture_output=True,
                text=True,
                timeout=timeout,
            )
            stderr = (proc.stderr or "").strip()
            stdout = (proc.stdout or "").strip()
            if proc.returncode != 0:
                return label, False, f"exit={proc.returncode} stderr={stderr!r}"
            if stderr:
                return label, False, f"non-empty stderr={stderr!r}"
            return label, True, f"exit=0 ({len(list(outdir.iterdir()))} outputs)"
        except subprocess.TimeoutExpired as exc:
            stderr_raw = exc.stderr or ""
            stdout_raw = exc.stdout or ""
            stderr = (
                stderr_raw.decode("utf-8", errors="replace")
                if isinstance(stderr_raw, bytes)
                else stderr_raw
            ).strip()
            stdout = (
                stdout_raw.decode("utf-8", errors="replace")
                if isinstance(stdout_raw, bytes)
                else stdout_raw
            ).strip()
            if stderr:
                return label, False, f"stderr before timeout: {stderr!r}"
            if "Time:" not in stdout and not list(outdir.iterdir()):
                return label, False, "timed out before producing progress or outputs"
            return label, True, f"healthy progress >{timeout:g}s ({len(list(outdir.iterdir()))} outputs)"


def main() -> None:
    args = parse_args()
    models = check_static_xml_and_index()
    if args.skip_cli:
        return

    resolved = shutil.which(args.morpheus_bin)
    if not resolved:
        raise SystemExit(
            f"Morpheus executable {args.morpheus_bin!r} not found on PATH. "
            "Install Morpheus or pass --skip-cli for static checks."
        )

    failures: list[tuple[str, str]] = []
    with ThreadPoolExecutor(max_workers=max(1, args.workers)) as pool:
        results = list(
            pool.map(lambda item: run_one_example(item, resolved, args.timeout), models)
        )

    for label, ok, detail in results:
        status = "PASS" if ok else "FAIL"
        print(f"  [{status}] {label:38} {detail}")
        if not ok:
            failures.append((label, detail))

    if failures:
        raise SystemExit(f"\n{len(failures)} bundled example(s) failed Morpheus CLI verification.")

    print(f"\nAll {len(models)} bundled examples passed Morpheus CLI verification.")


if __name__ == "__main__":
    main()
