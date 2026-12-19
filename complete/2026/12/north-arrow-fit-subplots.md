- pending-release: PyAutoArray@https://github.com/PyAutoLabs/PyAutoArray/pull/754
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/894
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/946

Fit subplots show the north arrow on their data panel (slice 2 of 3 of epic
`plot-a-north-arrow-on-every-data`).

The top-left Data panel of every imaging `fit.png` and the dirty-image panel of interferometer fits
now pass `north_arrow=True` (slice 1's `plot_array` keyword, drawn only for a north-up image). Model,
residual, chi-squared, signal-to-noise and source-plane panels get none. Interferometer dirty images
use `fit.dataset.sky_frame`, which stays `"unknown"` until north-up phase 2c, so no real interferometer
fit shows an arrow yet.

- PyAutoArray#754: `subplot_fit_imaging` data panel and the interferometer dirty-image panels.
- PyAutoGalaxy#894: the `plot_array` wrapper forwards `north_arrow` / `sky_frame`; imaging
  `subplot_fit`, `subplot_of_galaxy`, `subplot_fit_imaging_list`; interferometer dirty-image panels.
- PyAutoLens#946: imaging `subplot_fit` (+ `_x1_plane`, `_log10`, combined) and `subplot_of_planes`;
  interferometer `subplot_fit`, `subplot_fit_dirty_images`, `subplot_fit_interferometer_combined`.

Witness: `test_fit_north_arrow.py` in Array (3), Galaxy (4), Lens (4) find the arrow on the data panel
only for a north-up dataset and nowhere for an `unknown` frame; with the source reverted the north-up
tests fail (2 per repo). Tests: Array 194, Galaxy 21, Lens 36 passed; targeted smoke 55/63 (8
pre-existing stale-dataset `OrientationException`); independent Opus review CLEAN; Heart scoped GREEN.
CI green. PyAutoArray#754 merged unattended by the shift watcher on 2026-12-18 (its stage-2 shadow row
is in `autonomy_log.md`); PyAutoGalaxy#894 and PyAutoLens#946 merged unchanged by the human's /prm,
2026-12-19.

Epic `plot-a-north-arrow-on-every-data`: slice 2 done; slice 3 next.

- issue: https://github.com/PyAutoLabs/PyAutoArray/issues/753
- library-pr: https://github.com/PyAutoLabs/PyAutoArray/pull/754
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/894
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/946

## Original prompt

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
