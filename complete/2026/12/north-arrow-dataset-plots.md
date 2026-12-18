- pending-release: PyAutoArray@https://github.com/PyAutoLabs/PyAutoArray/pull/752
North arrow on north-up dataset plots — slice 1 of 3 of epic `plot-a-north-arrow-on-every-data`.

- `plot_array(..., north_arrow=False, sky_frame=None)`: data plots pass `north_arrow=True`; the arrow is
  drawn only when the image's sky frame is `"north_up"` (read via `orientation.sky_frame_from` before the
  numpy conversion; `sky_frame=` overrides for plain ndarray panels).
- `autoarray/plot/utils.py`: `draw_north_arrow` (N to +y, E to -x; reflected under `imshow_origin: lower`;
  every artist `gid="north_arrow"`) and `_conf_north_arrow` (defaults on when the key is missing).
- New config `visualize/general.yaml`: `general: north_arrow: true`.
- Imaging: Data / Data (log10) panels of the dataset subplots; Interferometer: the dirty image in all three
  dataset subplots. Noise maps, S/N maps, PSFs and dirty beams never get one.
- Decision taken: the interferometer dirty image follows `Interferometer.sky_frame`, which stays unknown
  until north-up phase 2c, so no real interferometer plot shows the arrow yet.

Verification: PyAutoArray plot + dataset 267 passed; witness 10/10; targeted smoke passed apart from
pre-existing stale-dataset OrientationException loads; independent Opus review FINDINGS fixed, re-review
CLEAN. CI green. Merged unchanged by the human's /prm, 2026-12-18. Next: slice 2 (Fit subplots pass
`north_arrow=True` on their data panel).

- issue: https://github.com/PyAutoLabs/PyAutoArray/issues/751
- library-pr: https://github.com/PyAutoLabs/PyAutoArray/pull/752

## Original prompt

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
