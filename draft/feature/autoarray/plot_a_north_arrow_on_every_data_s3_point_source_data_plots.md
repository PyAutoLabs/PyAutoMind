# Point-source data plots

Type: feature
Target: PyAutoLens
Repos:
- PyAutoLens
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: draft
Epic: plot-a-north-arrow-on-every-data
Phase: 3
Consequence: glance
Witness: unit tests find the arrow on a north-up point-source data plot and on the point fit subplot's data panel, and none when the frame is unknown.
Lane: any
Filed: 2026-12-18

Give `PointDataset` (or the image it is plotted over) a sky frame and draw the arrow on the point-source data plots (`autolens/point/plot/point_dataset_plots.py`) and the data panel of the point fit subplot.

## Seam

Slice 3 of 3 of `draft/feature/autoarray/plot_a_north_arrow_on_every_data.md` (epic `plot-a-north-arrow-on-every-data`): owns PyAutoLens; after slice 2 (Fit subplots show it on their data panel); last; needs slice(s) 1 merged first. One unattended run; reviewed against its own witness; revertible on its own PR(s).
