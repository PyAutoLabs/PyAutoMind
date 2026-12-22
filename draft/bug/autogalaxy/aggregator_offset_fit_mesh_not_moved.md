# `FitImagingAgg` rebuilds offset or rotated pixelized fits with the wrong mesh

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
- PyAutoLens
Themes:
- multi-band
- pixelization
- aggregator
Difficulty: small
Autonomy: supervised
Priority: high
Status: formalised
Consequence: judge
Witness: a unit test in each of PyAutoGalaxy and PyAutoLens saves a Delaunay fit with a fixed offset and roll, rebuilds it with `FitImagingAgg` and gets the live log evidence to 1e-8 relative. It fails on main.
Review-minutes: 15
Unattended: ready
Lane: any
Epic: joint-inversion
Filed: 2026-12-22

`agg_util.adapt_images_from` calls `AdaptImages.updated_via_instance_from` without the `dataset_model`, so the saved image-plane
mesh stays in the dataset's own frame while `FitDataset.grids` moves the data grid. The rebuilt fit, and any source plot made
from it, is wrong whenever `DatasetModel` has an offset or rotation. The search itself is not affected.

Measured 2026-12-22 on main, offset (0.037, -0.052)" and roll 20 degrees, Delaunay source:

| Library | Transform | live log evidence | rebuilt |
|---|---|---|---|
| PyAutoLens | none | 3336.518 | 3336.518 |
| PyAutoLens | offset + roll | 3294.408 | 3311.550 |
| PyAutoGalaxy | none | 1896.656 | 1896.656 |
| PyAutoGalaxy | offset + roll | 1674.866 | 1870.363 |

`al.agg.FitImagingJointAgg` passes the `dataset_model` and is right; use it as the reference. The instance whose
`dataset_model` is used must be the one being rebuilt (a free offset differs from sample to sample), not the prior medians.
