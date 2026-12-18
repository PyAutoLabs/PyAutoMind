# Fit subplots show it on their data panel

Type: feature
Target: PyAutoArray
Repos:
- PyAutoArray
- PyAutoGalaxy
- PyAutoLens
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: draft
Epic: plot-a-north-arrow-on-every-data
Phase: 2
Consequence: glance
Witness: unit tests on the imaging and interferometer fit subplots of PyAutoGalaxy and PyAutoLens find the arrow on the data panel only, for a north-up dataset, and nowhere for a `native` one.
Lane: any
Filed: 2026-12-18

The data panel (top left) of the imaging fit subplot (`fit.png`) and of the interferometer fit subplot draws the arrow for a north-up dataset, in PyAutoArray's fit plots and PyAutoGalaxy's and PyAutoLens's fit plotters. Model, residual and source-plane panels get none.

## Seam

Slice 2 of 3 of `draft/feature/autoarray/plot_a_north_arrow_on_every_data.md` (epic `plot-a-north-arrow-on-every-data`): owns PyAutoArray, PyAutoGalaxy, PyAutoLens; after slice 1 (Arrow in the shared plotting layer, on dataset plots); before slice 3 (Point-source data plots); needs slice(s) 1 merged first. One unattended run; reviewed against its own witness; revertible on its own PR(s).
