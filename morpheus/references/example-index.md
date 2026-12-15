# Bundled Example Index

Deterministic cross-file index of all 39 bundled MorpheusML v4 examples across `references/*-examples.md`.
Use this index to find the closest starting example by dimension, lattice, or plugin before opening a full category file.

Jump to a model after picking it here:

```bash
grep -n "^## <ModelName>" references/<category>-examples.md
```

## Models

| Category | Model | Dim | Lattice | Ver | Key Plugins / Mechanisms |
| --- | --- | --- | --- | --- | --- |
| `CPM` | `CPM_Game_of_Life` | 2D | `square` | v4 | `CPM`, `VolumeConstraint`, `SurfaceConstraint`, `Contact`, `CellDivision`, `CellDeath`, `NeighborhoodReporter` |
| `CPM` | `CellSorting_2D` | 2D | `square` | v4 | `CPM`, `VolumeConstraint`, `Contact`, `NeighborhoodReporter` |
| `CPM` | `CellSorting_3D` | 3D | `cubic` | v4 | `CPM`, `VolumeConstraint`, `Contact`, `NeighborhoodReporter`, `TiffPlotter` |
| `CPM` | `ConvergentExtension` | 2D | `square` | v4 | `CPM`, `VolumeConstraint`, `SurfaceConstraint`, `Contact`, `HomophilicAdhesion`, `PersistentMotion`, `MembraneProperty` |
| `CPM` | `Crypt` | 2D | `square` | v4 | `CPM`, `VolumeConstraint`, `SurfaceConstraint`, `Contact`, `DirectedMotion`, `CellDivision`, `CellDeath`, `ChangeCellType`, `Rule`, `Mapper`, `Domain` |
| `CPM` | `Persistence_2D` | 2D | `square` | v4 | `CPM`, `VolumeConstraint`, `SurfaceConstraint`, `FreezeMotion`, `Contact`, `PersistentMotion`, `MotilityReporter`, `Domain` |
| `CPM` | `PigmentCells` | 2D | `square` | v4 | `CPM`, `VolumeConstraint`, `SurfaceConstraint`, `DirectedMotion`, `Field`, `Diffusion`, `MembraneProperty`, `DiffEqn`, `NeighborhoodReporter`, `Mapper` |
| `CPM` | `Proliferation_2D` | 2D | `hexagonal` | v4 | `CPM`, `VolumeConstraint`, `SurfaceConstraint`, `Contact`, `CellDivision`, `Rule` |
| `CPM` | `Proliferation_3D` | 3D | `cubic` | v4 | `CPM`, `VolumeConstraint`, `SurfaceConstraint`, `Contact`, `CellDivision`, `MembraneProperty`, `Rule`, `TiffPlotter` |
| `CPM` | `Protrusion_2D` | 2D | `hexagonal` | v4 | `CPM`, `VolumeConstraint`, `SurfaceConstraint`, `ConnectivityConstraint`, `FreezeMotion`, `Contact`, `Protrusion`, `Field` |
| `CPM` | `Protrusion_3D` | 3D | `cubic` | v4 | `CPM`, `VolumeConstraint`, `SurfaceConstraint`, `Contact`, `Protrusion`, `Field`, `TiffPlotter` |
| `CPM` | `RunAndTumble` | 2D | `hexagonal` | v4 | `CPM`, `VolumeConstraint`, `ConnectivityConstraint`, `Contact`, `DirectedMotion`, `Rule`, `VectorRule`, `VectorEquation`, `Event`, `Function` |
| `CPM` | `Stigmergy_VectorField` | 2D | `square` | v4 | `CPM`, `VolumeConstraint`, `SurfaceConstraint`, `Contact`, `DirectedMotion`, `PersistentMotion`, `VectorField`, `VectorRule`, `MotilityReporter` |
| `PDE` | `ActivatorInhibitor_1D` | 1D | `linear` | v4 | `Field`, `Diffusion`, `DiffEqn`, `NodeLength` |
| `PDE` | `ActivatorInhibitor_2D` | 2D | `square` | v4 | `Field`, `Diffusion`, `DiffEqn`, `NodeLength` |
| `PDE` | `ActivatorInhibitor_Domain` | 2D | `square` | v4 | `Field`, `Diffusion`, `DiffEqn`, `Domain`, `NodeLength` |
| `PDE` | `ExcitableMedium_3D` | 3D | `cubic` | v4 | `Field`, `Diffusion`, `DiffEqn`, `NodeLength`, `TiffPlotter`, `VtkPlotter` |
| `PDE` | `TuringPatterns` | 2D | `square` | v4 | `Field`, `Diffusion`, `DiffEqn`, `Function`, `NodeLength` |
| `ODE` | `CellCycle` | 2D | `square` | v4 | `DiffEqn` |
| `ODE` | `CellCycleDelay` | 1D | `linear` | v4 | `DiffEqn`, `Equation`, `DelayProperty` |
| `ODE` | `CellCycle_Global` | 1D | `linear` | v4 | `DiffEqn` |
| `ODE` | `DeltaNotch` | 2D | `hexagonal` | v4 | `DiffEqn`, `NeighborhoodReporter` |
| `ODE` | `LateralSignaling` | 2D | `hexagonal` | v4 | `DiffEqn`, `Rule`, `Event`, `NeighborhoodReporter`, `HistogramLogger` |
| `ODE` | `MAPK_SBML` | 1D | `linear` | v4 | `DiffEqn` |
| `ODE` | `PredatorPrey` | 1D | `linear` | v4 | `DiffEqn`, `Rule`, `Event` |
| `Multiscale` | `AutocrineChemotaxis` | 2D | `square` | v4 | `CPM`, `VolumeConstraint`, `SurfaceConstraint`, `Contact`, `Chemotaxis`, `Field`, `Diffusion`, `DiffEqn`, `NeighborhoodReporter`, `NodeLength` |
| `Multiscale` | `CellCycle` | 2D | `hexagonal` | v4 | `CPM`, `VolumeConstraint`, `SurfaceConstraint`, `Contact`, `CellDivision`, `DiffEqn`, `Rule`, `Event` |
| `Multiscale` | `CellCycle_3D` | 3D | `cubic` | v4 | `CPM`, `VolumeConstraint`, `SurfaceConstraint`, `Contact`, `CellDivision`, `DiffEqn`, `Rule`, `Event`, `TiffPlotter` |
| `Multiscale` | `CellCycle_PDE` | 2D | `hexagonal` | v4 | `CPM`, `VolumeConstraint`, `SurfaceConstraint`, `Contact`, `CellDivision`, `Field`, `Diffusion`, `DiffEqn`, `Rule`, `Equation`, `Mapper` |
| `Multiscale` | `CellPolarity` | 3D | `cubic` | v4 | `CPM`, `VolumeConstraint`, `SurfaceConstraint`, `DirectedMotion`, `Field`, `Diffusion`, `MembraneProperty`, `DiffEqn`, `Rule`, `Event`, `Function`, `Mapper`, `NodeLength`, `TiffPlotter` |
| `Multiscale` | `CellPolarity_3D` | 3D | `cubic` | v4 | `CPM`, `VolumeConstraint`, `SurfaceConstraint`, `Contact`, `DirectedMotion`, `Field`, `Diffusion`, `MembraneProperty`, `DiffEqn`, `Rule`, `Mapper`, `NodeLength`, `TiffPlotter` |
| `Multiscale` | `Dictyostelium` | 2D | `square` | v4 | `CPM`, `VolumeConstraint`, `Contact`, `Chemotaxis`, `Field`, `Diffusion`, `DiffEqn`, `Rule`, `Function`, `Mapper`, `NodeLength` |
| `Multiscale` | `ExcitableTissue` | 2D | `square` | v4 | `CPM`, `VolumeConstraint`, `SurfaceConstraint`, `Contact`, `HomophilicAdhesion`, `DiffEqn`, `NeighborhoodReporter`, `NodeLength` |
| `Multiscale` | `PlanarCellPolarity` | 2D | `hexagonal` | v4 | `Field`, `Diffusion`, `MembraneProperty`, `DiffEqn`, `NeighborhoodReporter`, `Mapper`, `NodeLength`, `HistogramLogger` |
| `Multiscale` | `VascularPatterning` | 2D | `square` | v4 | `CPM`, `VolumeConstraint`, `Contact`, `Chemotaxis`, `Field`, `Diffusion`, `DiffEqn`, `Rule`, `NodeLength` |
| `Miscellaneous` | `FrenchFlag` | 2D | `square` | v4 | `Field`, `Equation`, `Mapper`, `NodeLength` |
| `Miscellaneous` | `GameOfLife` | 2D | `square` | v4 | `Rule`, `NeighborhoodReporter` |
| `Miscellaneous` | `GameOfLife_Global` | 2D | `square` | v4 | `Field`, `Rule`, `NeighborhoodReporter` |
| `Miscellaneous` | `ShellCA` | 1D | `linear` | v4 | `Field`, `Rule`, `NeighborhoodReporter` |

## Plugin & Mechanism Lookup

| Plugin / Mechanism | Examples (`Category/Model`) |
| --- | --- |
| `BoundaryValue` | `CPM/ConvergentExtension`, `CPM/Proliferation_3D`, `PDE/ActivatorInhibitor_Domain`, `Multiscale/Dictyostelium` |
| `CPM` | `CPM/CPM_Game_of_Life`, `CPM/CellSorting_2D`, `CPM/CellSorting_3D`, `CPM/ConvergentExtension`, `CPM/Crypt`, `CPM/Persistence_2D`, `CPM/PigmentCells`, `CPM/Proliferation_2D`, `CPM/Proliferation_3D`, `CPM/Protrusion_2D`, `CPM/Protrusion_3D`, `CPM/RunAndTumble`, `CPM/Stigmergy_VectorField`, `Multiscale/AutocrineChemotaxis`, `Multiscale/CellCycle`, `Multiscale/CellCycle_3D`, `Multiscale/CellCycle_PDE`, `Multiscale/CellPolarity`, `Multiscale/CellPolarity_3D`, `Multiscale/Dictyostelium`, `Multiscale/ExcitableTissue`, `Multiscale/VascularPatterning` |
| `CellArrows` | `CPM/Persistence_2D`, `CPM/RunAndTumble`, `Multiscale/CellPolarity`, `Multiscale/CellPolarity_3D`, `Multiscale/PlanarCellPolarity` |
| `CellDeath` | `CPM/CPM_Game_of_Life`, `CPM/Crypt` |
| `CellDivision` | `CPM/CPM_Game_of_Life`, `CPM/Crypt`, `CPM/Proliferation_2D`, `CPM/Proliferation_3D`, `Multiscale/CellCycle`, `Multiscale/CellCycle_3D`, `Multiscale/CellCycle_PDE` |
| `CellLabels` | `CPM/CellSorting_2D`, `CPM/CellSorting_3D`, `CPM/Proliferation_2D` |
| `ChangeCellType` | `CPM/Crypt` |
| `Chemotaxis` | `Multiscale/AutocrineChemotaxis`, `Multiscale/Dictyostelium`, `Multiscale/VascularPatterning` |
| `ConnectivityConstraint` | `CPM/Protrusion_2D`, `CPM/RunAndTumble` |
| `Contact` | `CPM/CPM_Game_of_Life`, `CPM/CellSorting_2D`, `CPM/CellSorting_3D`, `CPM/ConvergentExtension`, `CPM/Crypt`, `CPM/Persistence_2D`, `CPM/Proliferation_2D`, `CPM/Proliferation_3D`, `CPM/Protrusion_2D`, `CPM/Protrusion_3D`, `CPM/RunAndTumble`, `CPM/Stigmergy_VectorField`, `Multiscale/AutocrineChemotaxis`, `Multiscale/CellCycle`, `Multiscale/CellCycle_3D`, `Multiscale/CellCycle_PDE`, `Multiscale/CellPolarity_3D`, `Multiscale/Dictyostelium`, `Multiscale/ExcitableTissue`, `Multiscale/VascularPatterning` |
| `DelayProperty` | `ODE/CellCycleDelay` |
| `DiffEqn` | `CPM/PigmentCells`, `PDE/ActivatorInhibitor_1D`, `PDE/ActivatorInhibitor_2D`, `PDE/ActivatorInhibitor_Domain`, `PDE/ExcitableMedium_3D`, `PDE/TuringPatterns`, `ODE/CellCycle`, `ODE/CellCycleDelay`, `ODE/CellCycle_Global`, `ODE/DeltaNotch`, `ODE/LateralSignaling`, `ODE/MAPK_SBML`, `ODE/PredatorPrey`, `Multiscale/AutocrineChemotaxis`, `Multiscale/CellCycle`, `Multiscale/CellCycle_3D`, `Multiscale/CellCycle_PDE`, `Multiscale/CellPolarity`, `Multiscale/CellPolarity_3D`, `Multiscale/Dictyostelium`, `Multiscale/ExcitableTissue`, `Multiscale/PlanarCellPolarity`, `Multiscale/VascularPatterning` |
| `Diffusion` | `CPM/PigmentCells`, `PDE/ActivatorInhibitor_1D`, `PDE/ActivatorInhibitor_2D`, `PDE/ActivatorInhibitor_Domain`, `PDE/ExcitableMedium_3D`, `PDE/TuringPatterns`, `Multiscale/AutocrineChemotaxis`, `Multiscale/CellCycle_PDE`, `Multiscale/CellPolarity`, `Multiscale/CellPolarity_3D`, `Multiscale/Dictyostelium`, `Multiscale/PlanarCellPolarity`, `Multiscale/VascularPatterning` |
| `DirectedMotion` | `CPM/Crypt`, `CPM/PigmentCells`, `CPM/RunAndTumble`, `CPM/Stigmergy_VectorField`, `Multiscale/CellPolarity`, `Multiscale/CellPolarity_3D` |
| `Domain` | `CPM/Crypt`, `CPM/Persistence_2D`, `PDE/ActivatorInhibitor_Domain` |
| `Equation` | `ODE/CellCycleDelay`, `Multiscale/CellCycle_PDE`, `Miscellaneous/FrenchFlag` |
| `Event` | `CPM/RunAndTumble`, `ODE/LateralSignaling`, `ODE/PredatorPrey`, `Multiscale/CellCycle`, `Multiscale/CellCycle_3D`, `Multiscale/CellPolarity` |
| `Field` | `CPM/PigmentCells`, `CPM/Protrusion_2D`, `CPM/Protrusion_3D`, `PDE/ActivatorInhibitor_1D`, `PDE/ActivatorInhibitor_2D`, `PDE/ActivatorInhibitor_Domain`, `PDE/ExcitableMedium_3D`, `PDE/TuringPatterns`, `Multiscale/AutocrineChemotaxis`, `Multiscale/CellCycle_PDE`, `Multiscale/CellPolarity`, `Multiscale/CellPolarity_3D`, `Multiscale/Dictyostelium`, `Multiscale/PlanarCellPolarity`, `Multiscale/VascularPatterning`, `Miscellaneous/FrenchFlag`, `Miscellaneous/GameOfLife_Global`, `Miscellaneous/ShellCA` |
| `FreezeMotion` | `CPM/Persistence_2D`, `CPM/Protrusion_2D` |
| `Function` | `CPM/RunAndTumble`, `PDE/TuringPatterns`, `Multiscale/CellPolarity`, `Multiscale/Dictyostelium` |
| `Gnuplotter` | `CPM/CPM_Game_of_Life`, `CPM/CellSorting_2D`, `CPM/CellSorting_3D`, `CPM/ConvergentExtension`, `CPM/Crypt`, `CPM/Persistence_2D`, `CPM/PigmentCells`, `CPM/Proliferation_2D`, `CPM/Proliferation_3D`, `CPM/Protrusion_2D`, `CPM/Protrusion_3D`, `CPM/RunAndTumble`, `CPM/Stigmergy_VectorField`, `PDE/ActivatorInhibitor_2D`, `PDE/ActivatorInhibitor_Domain`, `PDE/ExcitableMedium_3D`, `PDE/TuringPatterns`, `ODE/DeltaNotch`, `ODE/LateralSignaling`, `Multiscale/AutocrineChemotaxis`, `Multiscale/CellCycle`, `Multiscale/CellCycle_3D`, `Multiscale/CellCycle_PDE`, `Multiscale/CellPolarity`, `Multiscale/CellPolarity_3D`, `Multiscale/Dictyostelium`, `Multiscale/ExcitableTissue`, `Multiscale/PlanarCellPolarity`, `Multiscale/VascularPatterning`, `Miscellaneous/FrenchFlag`, `Miscellaneous/GameOfLife`, `Miscellaneous/GameOfLife_Global` |
| `HistogramLogger` | `ODE/LateralSignaling`, `Multiscale/PlanarCellPolarity` |
| `HomophilicAdhesion` | `CPM/ConvergentExtension`, `Multiscale/ExcitableTissue` |
| `InitCellLattice` | `ODE/CellCycle`, `ODE/DeltaNotch`, `ODE/LateralSignaling`, `Miscellaneous/FrenchFlag`, `Miscellaneous/GameOfLife` |
| `InitCellObjects` | `CPM/ConvergentExtension`, `CPM/Persistence_2D`, `CPM/PigmentCells`, `CPM/Proliferation_3D`, `CPM/Protrusion_2D`, `CPM/Protrusion_3D`, `Multiscale/CellCycle`, `Multiscale/CellCycle_3D`, `Multiscale/CellCycle_PDE`, `Multiscale/CellPolarity`, `Multiscale/CellPolarity_3D`, `Multiscale/ExcitableTissue`, `Multiscale/PlanarCellPolarity` |
| `InitCircle` | `CPM/CellSorting_2D`, `CPM/CellSorting_3D`, `CPM/Persistence_2D`, `CPM/Proliferation_2D` |
| `InitProperty` | `CPM/ConvergentExtension`, `CPM/Crypt`, `ODE/DeltaNotch`, `Multiscale/CellCycle`, `Multiscale/CellCycle_3D`, `Multiscale/CellCycle_PDE`, `Multiscale/ExcitableTissue`, `Miscellaneous/GameOfLife` |
| `InitRectangle` | `CPM/Crypt`, `CPM/Stigmergy_VectorField`, `Multiscale/AutocrineChemotaxis`, `Multiscale/Dictyostelium`, `Multiscale/VascularPatterning` |
| `Logger` | `CPM/CellSorting_2D`, `CPM/CellSorting_3D`, `CPM/ConvergentExtension`, `CPM/Crypt`, `CPM/Persistence_2D`, `CPM/Proliferation_2D`, `CPM/Proliferation_3D`, `CPM/Protrusion_2D`, `CPM/RunAndTumble`, `PDE/ActivatorInhibitor_1D`, `PDE/ActivatorInhibitor_2D`, `PDE/TuringPatterns`, `ODE/CellCycle`, `ODE/CellCycleDelay`, `ODE/CellCycle_Global`, `ODE/DeltaNotch`, `ODE/LateralSignaling`, `ODE/MAPK_SBML`, `ODE/PredatorPrey`, `Multiscale/CellCycle`, `Multiscale/CellCycle_3D`, `Multiscale/CellCycle_PDE`, `Multiscale/CellPolarity`, `Multiscale/CellPolarity_3D`, `Miscellaneous/FrenchFlag`, `Miscellaneous/ShellCA` |
| `Mapper` | `CPM/Crypt`, `CPM/PigmentCells`, `Multiscale/CellCycle_PDE`, `Multiscale/CellPolarity`, `Multiscale/CellPolarity_3D`, `Multiscale/Dictyostelium`, `Multiscale/PlanarCellPolarity`, `Miscellaneous/FrenchFlag` |
| `MembraneLattice` | `CPM/ConvergentExtension`, `CPM/PigmentCells`, `CPM/Proliferation_3D`, `Multiscale/CellPolarity`, `Multiscale/CellPolarity_3D`, `Multiscale/PlanarCellPolarity` |
| `MembraneProperty` | `CPM/ConvergentExtension`, `CPM/PigmentCells`, `CPM/Proliferation_3D`, `Multiscale/CellPolarity`, `Multiscale/CellPolarity_3D`, `Multiscale/PlanarCellPolarity` |
| `MotilityReporter` | `CPM/Persistence_2D`, `CPM/Stigmergy_VectorField` |
| `NeighborhoodReporter` | `CPM/CPM_Game_of_Life`, `CPM/CellSorting_2D`, `CPM/CellSorting_3D`, `CPM/PigmentCells`, `ODE/DeltaNotch`, `ODE/LateralSignaling`, `Multiscale/AutocrineChemotaxis`, `Multiscale/ExcitableTissue`, `Multiscale/PlanarCellPolarity`, `Miscellaneous/GameOfLife`, `Miscellaneous/GameOfLife_Global`, `Miscellaneous/ShellCA` |
| `NodeLength` | `PDE/ActivatorInhibitor_1D`, `PDE/ActivatorInhibitor_2D`, `PDE/ActivatorInhibitor_Domain`, `PDE/ExcitableMedium_3D`, `PDE/TuringPatterns`, `Multiscale/AutocrineChemotaxis`, `Multiscale/CellPolarity`, `Multiscale/CellPolarity_3D`, `Multiscale/Dictyostelium`, `Multiscale/ExcitableTissue`, `Multiscale/PlanarCellPolarity`, `Multiscale/VascularPatterning`, `Miscellaneous/FrenchFlag` |
| `PersistentMotion` | `CPM/ConvergentExtension`, `CPM/Persistence_2D`, `CPM/Stigmergy_VectorField` |
| `Protrusion` | `CPM/Protrusion_2D`, `CPM/Protrusion_3D` |
| `Rule` | `CPM/Crypt`, `CPM/Proliferation_2D`, `CPM/Proliferation_3D`, `CPM/RunAndTumble`, `ODE/LateralSignaling`, `ODE/PredatorPrey`, `Multiscale/CellCycle`, `Multiscale/CellCycle_3D`, `Multiscale/CellCycle_PDE`, `Multiscale/CellPolarity`, `Multiscale/CellPolarity_3D`, `Multiscale/Dictyostelium`, `Multiscale/VascularPatterning`, `Miscellaneous/GameOfLife`, `Miscellaneous/GameOfLife_Global`, `Miscellaneous/ShellCA` |
| `SurfaceConstraint` | `CPM/CPM_Game_of_Life`, `CPM/ConvergentExtension`, `CPM/Crypt`, `CPM/Persistence_2D`, `CPM/PigmentCells`, `CPM/Proliferation_2D`, `CPM/Proliferation_3D`, `CPM/Protrusion_2D`, `CPM/Protrusion_3D`, `CPM/Stigmergy_VectorField`, `Multiscale/AutocrineChemotaxis`, `Multiscale/CellCycle`, `Multiscale/CellCycle_3D`, `Multiscale/CellCycle_PDE`, `Multiscale/CellPolarity`, `Multiscale/CellPolarity_3D`, `Multiscale/ExcitableTissue` |
| `SurfacePlot` | `PDE/ActivatorInhibitor_2D`, `PDE/TuringPatterns`, `Multiscale/CellPolarity`, `Multiscale/CellPolarity_3D`, `Miscellaneous/ShellCA` |
| `System` | `CPM/PigmentCells`, `CPM/Proliferation_2D`, `CPM/Stigmergy_VectorField`, `PDE/ActivatorInhibitor_1D`, `PDE/ActivatorInhibitor_2D`, `PDE/ActivatorInhibitor_Domain`, `PDE/ExcitableMedium_3D`, `PDE/TuringPatterns`, `ODE/CellCycle`, `ODE/CellCycleDelay`, `ODE/CellCycle_Global`, `ODE/DeltaNotch`, `ODE/LateralSignaling`, `ODE/MAPK_SBML`, `ODE/PredatorPrey`, `Multiscale/AutocrineChemotaxis`, `Multiscale/CellCycle`, `Multiscale/CellCycle_3D`, `Multiscale/CellCycle_PDE`, `Multiscale/CellPolarity`, `Multiscale/CellPolarity_3D`, `Multiscale/Dictyostelium`, `Multiscale/ExcitableTissue`, `Multiscale/PlanarCellPolarity`, `Multiscale/VascularPatterning`, `Miscellaneous/GameOfLife`, `Miscellaneous/GameOfLife_Global`, `Miscellaneous/ShellCA` |
| `TiffPlotter` | `CPM/CellSorting_3D`, `CPM/Proliferation_3D`, `CPM/Protrusion_3D`, `PDE/ExcitableMedium_3D`, `Multiscale/CellCycle_3D`, `Multiscale/CellPolarity`, `Multiscale/CellPolarity_3D` |
| `VectorEquation` | `CPM/RunAndTumble` |
| `VectorField` | `CPM/Stigmergy_VectorField` |
| `VectorRule` | `CPM/RunAndTumble`, `CPM/Stigmergy_VectorField` |
| `VolumeConstraint` | `CPM/CPM_Game_of_Life`, `CPM/CellSorting_2D`, `CPM/CellSorting_3D`, `CPM/ConvergentExtension`, `CPM/Crypt`, `CPM/Persistence_2D`, `CPM/PigmentCells`, `CPM/Proliferation_2D`, `CPM/Proliferation_3D`, `CPM/Protrusion_2D`, `CPM/Protrusion_3D`, `CPM/RunAndTumble`, `CPM/Stigmergy_VectorField`, `Multiscale/AutocrineChemotaxis`, `Multiscale/CellCycle`, `Multiscale/CellCycle_3D`, `Multiscale/CellCycle_PDE`, `Multiscale/CellPolarity`, `Multiscale/CellPolarity_3D`, `Multiscale/Dictyostelium`, `Multiscale/ExcitableTissue`, `Multiscale/VascularPatterning` |
| `VtkPlotter` | `PDE/ExcitableMedium_3D` |
