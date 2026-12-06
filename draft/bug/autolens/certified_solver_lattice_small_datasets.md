# CertifiedPointSolver lattice breaks under PYAUTO_SMALL_DATASETS=1

Consequence: glance
Witness: `PYAUTO_SMALL_DATASETS=1 python scripts/cluster/simulator.py` in autolens_workspace (branch feature/certified-solver-cluster-scripts) runs to completion.

Found 2026-12-06 by the phase 3 worker of PyAutoLabs/PyAutoLens#909 (autolens_workspace cluster scripts switching to `al.CertifiedPointSolver`).

`autolens/point/solver/certified/lattice.py` `_library_lattice` builds its step-0 container from
`aa.Grid2D.uniform(shape_native=(n_y, n_x), pixel_scales=scale, origin=centre)`. Under the smoke profile's
`PYAUTO_SMALL_DATASETS=1` that grid is shrunk to 16x16 at 0.6", so the lattice no longer covers the field box and
`lattice()` raises `AssertionError: step-0 lattice does not cover the field box: 16639 of 36008 sample points uncovered`.
Every workspace script using the certified solver therefore fails workspace smoke (the default profile sets
PYAUTO_SMALL_DATASETS=1).

Fix: pass `respect_small_datasets=False` in that `Grid2D.uniform` call (the lattice's extent is load-bearing; the
user's own grid is still capped, which only shrinks the field). Add a unit test that builds a solver with the env var
set. Blocks the autolens_workspace phase 3 PR (feature/certified-solver-cluster-scripts, not yet opened).
