# Arrow in the shared plotting layer, on dataset plots

Type: feature
Target: PyAutoArray
Repos:
- PyAutoArray
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: draft
Epic: plot-a-north-arrow-on-every-data
Phase: 1
Consequence: glance
Witness: unit tests show the arrow artist on the data panel of a north-up imaging dataset plot and on a north-up interferometer dirty image, none on a `native` dataset, and none when the config switch is off.
Lane: any
Filed: 2026-12-18
Verified: 2026-12-18 f2fc5152 (PyAutoArray)

Add a north and east arrow to PyAutoArray's shared plotting layer, drawn on a data image only when its `sky_frame` is `"north_up"`, with a config switch to turn it off. Use it on the imaging dataset plots (`autoarray/dataset/plot/imaging_plots.py`) and the interferometer dirty image (`interferometer_plots.py`).

## Seam

Slice 1 of 3 of `draft/feature/autoarray/plot_a_north_arrow_on_every_data.md` (epic `plot-a-north-arrow-on-every-data`): owns PyAutoArray; first — nothing before it; before slice 2 (Fit subplots show it on their data panel). One unattended run; reviewed against its own witness; revertible on its own PR(s).
