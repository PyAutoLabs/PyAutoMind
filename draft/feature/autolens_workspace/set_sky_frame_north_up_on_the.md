# Set sky_frame="north_up" on the point-source datasets in the workspace, so their positions…

Type: feature
Target: autolens_workspace
Repos:
- PyAutoLens
- autolens_workspace
- autolens_workspace_test
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Blocked-by: PyAutoLens#956
Consequence: glance
Witness: running `scripts/point_source/simulator.py` then `scripts/point_source/plot.py` gives a positions panel with a north arrow, and the written `point_dataset.json` holds `sky_frame: north_up`; every committed real dataset either sets the frame with its evidence noted or is listed in the PR as unknown.
Review-minutes: 2
Unattended: ready
Lane: any

Set sky_frame="north_up" on the point-source datasets in the workspace, so their positions panels show a north arrow

PyAutoLens#956 adds the optional `PointDataset.sky_frame` and draws a north arrow on positions panels when it is set. No workspace script or simulator sets it, so every existing point dataset still shows no arrow.

**Blocked on:** PyAutoLens#956 merging (open on 2026-12-22). Read the merged `PointDataset` docstring first, in case the name or the accepted values changed in review.

## What to do

1. Simulators: pass `sky_frame="north_up"` where a script builds a `PointDataset(...)`, and say in one line of prose what it declares: +y is north and +x is west. Scripts in autolens_workspace which call `PointDataset(` today:
   - `scripts/point_source/`: `simulator.py`, `simulator_sample.py`, `start_here.py`, `plot.py`, `fit.py`
   - `scripts/point_source/features/`: `multiple_sources/simulator.py`, `extra_galaxies/simulator.py`, `deblending/simulator.py`, `scaling_relation/simulator.py`, `scaling_relation/fit.py`, `scaling_relation/likelihood_function.py`
   - `scripts/cluster/`: `simulator.py`, `plot.py`, `csv_api.py`
   Some of these calls may be prose or rebuild a loaded dataset. Check each one.
2. Committed real data: `dataset/point_source/rxj1131/*.json` and `dataset/cluster/a2744/`. Set the frame only after confirming the orientation from the source of the positions. Setting it wrongly draws a wrong arrow, which is worse than none.
3. Cluster datasets load from CSV. #956 writes and reads an optional `sky_frame` column, which must be the same for every row of a source. Regenerate any committed CSV whose simulator now sets it.
4. autolens_workspace_test also calls `PointDataset(` in `scripts/point_source/simulators/point_source.py`, `scripts/point_source/simulators/simple.py` and `scripts/cluster/simulator.py`. Decide whether any should set it, as a check that the arrow is drawn.

## Do not

- Set it where +y is not north or +x is not west, or where the orientation is unknown.
- Make "north_up" the library default: an undeclared frame must keep showing no arrow.

## Done when

- Positions panels from the simulated point datasets show the arrow, checked by eye on rendered figures.
- Each committed real dataset either sets the frame with its evidence noted, or is listed as unknown.

<!-- formalised by the Intake (Conception) Agent on 2026-12-22 from file:/tmp/claude-0/s/385619322880/scratchpad/intake/sky.txt -->
