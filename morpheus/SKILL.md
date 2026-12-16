---
name: morpheus
description: Authors, translates, runs, validates, and debugs Morpheus/MorpheusML simulation models (Cellular Potts/CPM, ODE, PDE/reaction-diffusion, and multiscale) using bundled reference models and the MorpheusML tag reference. Use when working with Morpheus XML model files or the morpheus CLI, or when reproducing a published multicellular model in Morpheus.
license: Apache-2.0
metadata:
  author: MorpheusAI
  version: "1.6.1"
---

# Morpheus

MorpheusML is the XML model language of the Morpheus multicellular simulator. Running simulations requires a local Morpheus installation; authoring XML does not.

## Operating Contract

For create, translate, fix, or reproduce tasks, run the model by default when Morpheus is available and refine it from observed outputs. For review or diagnosis, report findings without rewriting or running the model unless asked. Valid XML alone does not establish successful biological or visual reproduction.

## Authoring and Validation Workflow

1. **Ground the target.** State the model class, requested observable, and material assumptions.
   - For paper-based work, use text and methods for mechanisms, entities, equations, parameters, and initial or boundary conditions.
   - Map physical-to-lattice scales upfront (`NodeLength`, `MCSDuration`, target cell volume in lattice sites, time horizon, and quantitative target values or ranges from the paper).
   - Use relevant figures, captions, and surrounding text for qualitative targets such as clustering, fronts, stripes, spots, gradients, lumen formation, or invasion.
   - Record inferred or approximated values instead of presenting them as reported facts.
   - If the source uses another simulator or formalism, consult [Off-Lattice & Other-Simulator Translation Guide](#off-lattice--other-simulator-translation-guide) to translate its biology, scales, and observables before writing XML.
2. **Choose a grounded starting model.** Follow [Sources and Tool Routing](#sources-and-tool-routing). Check `references/example-index.md` first to locate the closest example by dimension, lattice, and plugins, then read that example and `references/model-template.md`. Use the official model repository when bundled references lack a suitable example, and consult `references/morpheusml-doc.md` or official source code for unfamiliar constructs or version-sensitive behavior.
3. **Adapt minimally.** Preserve known-good ordering and nesting. Change only the mechanisms, parameters, geometry, initialization, and analysis required by the target.
4. **Validate structure.** Check [MorpheusML Quick Reference](#morpheusml-quick-reference) and [Top MorpheusML Physics & Runtime Pitfalls](#top-morpheusml-physics--runtime-pitfalls), then verify every symbol relationship, model-specific section, contact name, equation reference, and configured output before execution.
5. **Run at reduced scale first.** For create, translate, fix, or reproduce tasks, create a separate reduced-scale configuration whenever Morpheus execution is available. Use smaller lattice dimensions, fewer cells or population members, and a shorter `StopTime` as appropriate. Preserve the mechanisms, geometry class, boundary types, and relative parameter relationships needed for the reduced run to remain meaningful. If execution is unavailable, leave runtime and phenotype explicitly unverified and continue to step 8 with structural validation only.
6. **Iterate at reduced scale.**
   - Confirm exit code zero, progression to `StopTime`, configured PNG and/or CSV outputs, and no remaining stderr error.
   - Inspect early and late frames alongside quantitative CSV observables (initial/min/max/final values, NaN/Inf checks, and actual dynamical change from `t0`), not PNG appearance alone, and compare with the requested phenomenon.
   - Make one conservative, evidence-backed correction at a time and repeat the reduced run.
   - Estimate whether the target-scale run fits the available time and resources. Do not scale up while failures, timeouts, or unexplained behavior remain.
7. **Validate at target scale.** After the reduced-scale gate passes, restore the target dimensions, populations, and duration. Run the target model and repeat both the technical and visual or biological evidence checks. Reduced-scale success does not establish a scale-dependent target phenotype.
   - Optional robustness check: when time permits and mechanisms or stochasticity are central, verify the candidate with a quick mechanistic sanity check (e.g., disabling a key coupling via `--set` or a scratch copy) and/or a second `--seed` on stochastic models, without overwriting the canonical model.
8. **Report the result.** Distinguish structural validation, reduced-scale behavior, and target-scale evidence. State anything that could not be executed or verified.

## MorpheusML Quick Reference

### Core Invariants

- Never invent XML tags or attributes. Ground each unfamiliar construct in a compatible bundled or official model, `references/morpheusml-doc.md`, or the official Morpheus source code.
- Prefer a minimal adaptation of the closest reference model over XML written from scratch.
- New models use `<MorpheusModel version="4">` (or `version="5"`, the latest MorpheusML version where supported; use `version="4"` when targeting v4 validators or examples) and contain `Description`, `Space`, `Time`, and `Analysis`.
- `Description` contains a `Title`. `Space` contains a `Lattice` with `Neighborhood`, `Size`, and `BoundaryConditions`, plus a `SpaceSymbol`. `Time` contains `StartTime`, `StopTime`, and `TimeSymbol`.
- Every `symbol-ref` resolves to a defined symbol. Every contact pair names existing `CellType` values.
- CPM models include `CellTypes`, `CPM`, and `CellPopulations`. `MonteCarloSampler` has `MetropolisKinetics` with temperature. In 2D CPM models, biological cell types normally include `ConnectivityConstraint` unless the requested biology or closest reference justifies fragmentation.
- PDE fields include `Diffusion`; their systems contain matching `DiffEqn` references.
- `Analysis` contains native outputs appropriate to the task: `<Gnuplotter>` with `<Terminal name="png"/>` for visual validation and `<Logger>` with `<TextOutput/>` for numerical CSV output. Logger-only models are valid when no visual phenotype needs inspection.
- In `Gnuplotter`, use `Cells value="cell.type"` or `cell.id` for CPM and `Field symbol-ref="..."` for PDE.

### Model Types

| Class | Typical use | Required model-specific structure |
| --- | --- | --- |
| CPM | Cell sorting, migration, proliferation, adhesion, shape | `CellTypes`, `CPM`, `CellPopulations` |
| PDE | Reaction-diffusion, Turing patterns, morphogen gradients | Global `Field`, `Diffusion`, `System` with `DiffEqn` |
| ODE | Signaling, cell cycle, gene regulation | `System` with `DiffEqn` in `Global` or a `CellType` |
| Multiscale | Chemotaxis with signaling, cell-cycle/field coupling, tissue patterning | Relevant CPM, PDE, and ODE structures combined |
| Miscellaneous | Cellular automata or models outside the classes above | Closest verified reference structure |

## Top MorpheusML Physics & Runtime Pitfalls

Check these before every simulation run; most cause either an immediate CLI crash or silent physical errors:

- **Never pre-divide `<Diffusion rate>` by `NodeLength²` when `<NodeLength>` is set.** Morpheus applies the lattice `NodeLength` internally to PDE diffusion. Enter the physical diffusion coefficient directly in `(NodeLength unit)² / (Time unit)` (pre-dividing silently rescales $D$ by $1/\Delta x^2$). Note also that in Morpheus 2.3+, `System/@time-scaling` scales coupled `Diffusion` along with reactions.
- **Exact CLI syntax traps:**
  - CSV delimiter: `<TextOutput separator="comma"/>` (valid values: `tab`, `comma`, `semicolon` — never `separator=","`).
  - Frozen/immotile cells: `<FreezeMotion><Condition>1</Condition></FreezeMotion>` (never bare `<FreezeMotion/>` or an attribute `condition="1"`).
  - Exact `System/@solver` strings: `"Dormand-Prince [adaptive, O(5)]"`, `"Cash-Karp [adaptive, O(5)]"`, `"Bogacki-Shampine [adaptive, O(3)]"`, `"Runge-Kutta [fixed, O(4)]"`, `"Heun [fixed, O(2)]"`, `"Euler [fixed, O(1)]"`, or `"Euler-Maruyama [stochastic, O(1)]"` — capitalized short names like `"Euler"` or `"RK4"` fail in the CLI.
- **Always emit native `<Gnuplotter>` PNGs and `<Logger>` CSVs inside `model.xml`.** Never rely solely on `<TiffPlotter>` plus external Python postprocessing for primary visualization or quantitative checks.
- **Silent physics, unit, and scoping gotchas:**
  - `ShapeSurface/@scaling`: use `"norm"` (isotropic perimeter/interface length in node lengths) for new models; `"none"` counts raw neighbor sites, `"size"` uses neighborhood fraction, and `"compat-cc3d"` emulates legacy unscaled 1st-order CompuCell3D surface/contact conventions.
  - `SurfaceConstraint mode="aspherity"`: `target="1.0"` is a circle (2D) or sphere (3D) of equal area/volume (dimensionless ratio, not raw perimeter); use `mode="surface"` for explicit perimeter/surface targets.
  - `ConnectivityConstraint` is **2D-only** — omit it on 3D `cubic` lattices.
  - `VolumeConstraint/@target` is always in **lattice sites (pixels/voxels)**, not physical area or volume.
  - `SpaceSymbol` returns **unscaled lattice indices** (not multiplied by `NodeLength`).
  - `MCSDuration` links CPM Monte Carlo Steps to global simulation time; keep it synchronized with `StopTime`, `System/@time-step`, and physical rates.
  - `medium` `CellType` (or `<Global>`): define a `0` `<Constant>`/`<Property>` for any cell symbol referenced in global PDE `DiffEqn` expressions so medium sites resolve cleanly.
  - `MechanicalLink` only forms spring links between cells of the **same `CellType`**.
  - `ColorMap` colors: Morpheus CLI accepts `#RRGGBB` hex colors, while Morpheus GUI Fixboard replaces them with named `cpmColors` (e.g., `white`, `black`, `red`, `blue`, `green`, `yellow`, `orange`, `cyan`, `magenta`, `gray`, `light-blue`, `dark-green`); use named colors when GUI compatibility is needed.
  - `Logger` CSV aggregation & exact $N$-point sampling: aggregate cell/field quantities with `<Mapper>` (`sum`, `average`, `minimum`, `maximum`) into global `<Variable>` symbols before logging population summaries. To log exactly $N$ evenly spaced points including both `StartTime` ($t_0$) and `StopTime` ($t_1$), set `time-step="(t_1 - t_0) / (N - 1)"` (e.g., $t \in [0, 100]$ with 11 points uses `time-step="10"`).

## Off-Lattice & Other-Simulator Translation Guide

Use this as a mechanism-idiom lookup and approximation boundary check, not a rigid recipe:

- **CompuCell3D (CPM) -> Morpheus CPM:** Map contact energies to `<Interaction>/<Contact>`, temperature to `<MetropolisKinetics>`, and gradient sensing to `<Chemotaxis>`. Use `<ShapeSurface scaling="compat-cc3d">` only when preserving unscaled legacy CC3D energies verbatim; otherwise prefer `scaling="norm"` and recalibrate energies. Note that Morpheus has no general cross-type `FocalPointPlasticity` spring plugin (only same-`CellType` `MechanicalLink`).
- **Center-based / Off-lattice (PhysiCell, Chaste, particle-force models) -> Morpheus CPM:** Represent cell compressibility with `VolumeConstraint`, cortical tension with `SurfaceConstraint`, short-range adhesion/repulsion with `Contact`, and motility with `PersistentMotion`, `DirectedMotion`, or `Chemotaxis`. For explicit spring-like cell–cell forces, consider Morpheus's **`MechanicalLink`** plugin as an approximation of a force-based paradigm (equilibrium distance equals the sum of circular/spherical radii; note it currently connects cells of the **same `CellType`** only). If reducing a 3D off-lattice system to a 2D cross-section, convert spherical volumes to circular areas ($\pi R^2$), scale areal densities and division counts consistently, and note that 3D neighbor coordination and out-of-plane motion are not represented.
- **Vertex & apical-constriction models -> approximation boundaries:** Morpheus CPM represents cells as discrete lattice domains rather than explicit vertex–edge meshes with line tensions or apical/basal edge springs. Approximate tissue bending or buckling only when polarized/anisotropic adhesion, active motility, or field coupling is a defensible surrogate, and disclose the geometric/mechanical boundary honestly instead of faking target shapes with timed masks or pre-placed schedules.
- **Three translation invariants:**
  1. Map physical scales first (`NodeLength`, `MCSDuration`, target cell volume in lattice sites, and simulation time horizon).
  2. Verify the qualitative mechanism at reduced scale before tuning quantitative parameters.
  3. Never substitute a pure continuum field surrogate for a cell-resolved source model (fields may support explicit cells, not replace them).

## Sources and Tool Routing

Keep source authority distinct:

- Supplied papers and user artifacts establish the requested biology, parameters, and target phenotype.
- Compatible Morpheus models, documentation, and source code establish valid MorpheusML structure and runtime semantics.
- Observed simulation outputs establish what the generated model actually does.
- Reference models are structural and mechanistic evidence, not proof that the requested paper result was reproduced.

### Bundled References

Load only references relevant to the current decision. Start with `references/example-index.md` to pick the closest example, then `grep -n` for the exact entry instead of reading whole files:

```bash
grep -n "Chemotaxis" references/example-index.md            # find examples using a plugin
grep -n "^# Chemotaxis" references/morpheusml-doc.md        # one tag or plugin
grep -n "^## CellSorting_2D" references/cpm-examples.md     # one example model
grep -n "<Chemotaxis" references/*-examples.md              # raw XML occurrences
```

- `references/example-index.md` — cross-file table of all bundled v4 models (dimension, lattice, version, plugins) plus reverse plugin -> examples lookup
- `references/model-template.md` — minimal MorpheusML v4 skeleton
- `references/morpheusml-doc.md` — tag and attribute reference
- `references/cpm-examples.md` — cell sorting, migration, proliferation, adhesion, and cell shape
- `references/pde-examples.md` — reaction-diffusion, Turing patterns, and morphogen gradients
- `references/ode-examples.md` — signaling, cell-cycle, and gene-regulation systems
- `references/multiscale-examples.md` — coupled CPM, PDE, and ODE models
- `references/miscellaneous-examples.md` — cellular automata and other models
- `assets/` — TIFF domain images loaded by the `Crypt` and `ActivatorInhibitor_Domain` examples through `<Domain><Image path="assets/..."/>`. Morpheus resolves this path relative to the directory it is launched from, so when adapting either model, copy the TIFF next to the new model and update the path, or use an absolute path.

### Official External Sources

The bundled references are a curated offline starting point, not the only or necessarily newest Morpheus resources. When web access is available, consult official sources selectively:

- [Morpheus Model Repository](https://morpheus.gitlab.io/model/) — search built-in, contributed, and published models for closer structural or biological examples. Check each model's category and provenance rather than treating every contribution as normative. The underlying files and history are available in the [model repository on GitLab](https://gitlab.com/morpheus.lab/model-repo).
- [Morpheus source code](https://gitlab.com/morpheus.lab/morpheus) — consult for release-specific feature support, XML parsing, plugin behavior, and runtime semantics when models or documentation are ambiguous.

Match external material to the installed Morpheus version. The Morpheus CLI is stricter than the Morpheus GUI Fixboard and does not auto-upgrade all legacy versions (for example, Morpheus 2.4.1 CLI fails on MorpheusML v1 files with `Unable to upgrade MorpheusML model from 1 to 2!`). Port older models explicitly to MorpheusML v4 (or v5 where supported) and verify them in the CLI.

### Tool Selection

When the Morpheus MCP server is available, use its 7 exposed tools as the primary interface. Tool names below are fully qualified with the server name `morpheus`; if the server is registered under another name, substitute that name.

- `morpheus:render_pdf_pages` — render only relevant PDF pages (figures, equations, parameter tables).
- `morpheus:write_model_xml` — write and version canonical `model.xml` with static structural and pitfall checks.
- `morpheus:lint_morpheus_model` — run deterministic preflight linting plus a zero-step Morpheus parser/symbol dry-run before executing an attempt.
- `morpheus:smoke_test_morpheus` — run a short-horizon pilot in `.smoke_tests/` with `--perf-stats`, projected full-run runtime warning, and early NaN/Inf check (supports Step 5).
- `morpheus:run_morpheus_model` — execute full numbered attempts (supports `--seed` and `--set` parameter overrides; returns head+tail logs and a compact CSV digest).
- `morpheus:inspect_morpheus_csv` — auto-parse Logger CSV/TSV outputs (per-cell or time-series) for time coverage, NaN/Inf counts, and quantitative summary stats.
- `morpheus:sample_output_images` — select representative PNGs (and optional 640px contact sheet) to inspect directly with an image-capable tool.

Search and read bundled references (`references/example-index.md`, `references/morpheusml-doc.md`, `references/*-examples.md`) and run logs or text files directly with shell tools (`rg`/`grep`). Use direct filesystem or CLI operations when MCP is unavailable, lacks the needed operation, or the user explicitly requests CLI commands.

### CLI Fallback

Verify the executable with `morpheus --help`, then run each attempt with an explicit model file and a fresh output directory:

```bash
morpheus -f model.xml --outdir attempts/attempt_001/
```

Always pass both `-f` and `--outdir`; wrapped environments reject runs without them. Use `--num-threads N` for threads and `--seed N` to fix the random seed. Expected artifacts may include `model_graph.dot`, `plot-N_NNNNN.png`, and `logger.csv`. A clean run reaches `StopTime`; artifact presence must match the configured `Analysis` outputs.

## Troubleshooting

Diagnose the first concrete failure before changing the model.

| Symptom | Check first | Minimal response |
| --- | --- | --- |
| Unknown tag or attribute | Exact spelling and nesting in a compatible model or MorpheusML docs | Replace only the unsupported construct |
| Unable to upgrade MorpheusML model | `<MorpheusModel version="...">` and legacy tags (`CellReporter`, short solver names, old `Logger`/`CPM`) | Port explicitly to `version="4"` (or `5`) using v4 syntax |
| Symbol not found | Definitions, `medium` defaults, and every `symbol-ref` | Repair the mismatched reference or define the missing constant |
| Cell type not found | `Contact` names against `CellType name` values | Make names identical |
| Cannot parse value | Exact solver string, `separator` enum, `cpmColors` name, or expression syntax | Correct the value, not surrounding structure |
| No PNG or CSV | Configured `Gnuplotter` or `Logger` outputs | Add only the output the task requires |
| Timeout or hang | Lattice size, `StopTime`, and output frequency | Reduce the smallest dominant workload factor |
| Segmentation fault right after "Can't find gnuplot" | Whether `gnuplot` is on `PATH` | Install gnuplot or pass `--gnuplot-path`; do not change the model |
| Segmentation fault | Lattice, boundaries, initialization, and malformed structures | Compare the failing section with a working reference |
| Valid run, wrong behavior | `Diffusion`/`NodeLength` scaling, `MCSDuration`, `SurfaceConstraint` mode, initial/boundary conditions | Change one evidence-backed cause and rerun |

For CPM outputs, inspect cell boundaries, fragmentation, sorting, and motion. For PDE outputs, inspect expected gradients, spots, stripes, waves, or steady states. Treat all-black, all-white, or static frames as evidence to inspect visualization bounds and model dynamics, not as proof of a specific cause.
