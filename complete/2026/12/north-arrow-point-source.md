- completed: 2026-12-24
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/956
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/956
- epic: plot-a-north-arrow-on-every-data (slice 3 of 3)
- summary: `PointDataset` gains `sky_frame` ("unknown" by default, or "north_up"). Point-source position panels draw the north arrow only when the frame is known.
- what users see: existing point datasets show no arrow on positions panels until someone sets `sky_frame="north_up"`. No workspace script or simulator sets it yet.
- known limits: "north_up" declared for offsets with +x east gives a wrong arrow; the arrow looks thin on white panels (`draft/feature/autoarray/give_draw_north_arrow_a_colour_option.md`).
- not run: independent review and workspace smoke tests. Before merging, the PR was tested merged with that day's main: point plot and dataset, cluster and plot tests, 163 passed.

## Original prompt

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
