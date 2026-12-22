## dataset-grid-transforms
- issue: https://github.com/PyAutoLabs/PyAutoArray/issues/767
- completed: 2026-12-22
- library-pr: https://github.com/PyAutoLabs/PyAutoArray/pull/768
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/901
- pending-release: PyAutoArray@https://github.com/PyAutoLabs/PyAutoArray/pull/768
- summary: `Grid2D.padded_grid_from` keeps a grid's shift, rotation and linear map, so data simulated on a transformed grid contains the transform. It raises for coordinates which are not an affine transform of the uniform grid.
- also fixed: the over-sampled PSF route (`OperateImage.convolved_padded_image_2d_from`, PyAutoGalaxy#901) had its own copy of the padding code with the same bug; non-square kernels padded over sample sizes on the wrong axes.
- tests: noiseless simulate-and-fit with chi-squared zero for every transform, ordinary and over-sampled PSF, in PyAutoGalaxy and PyAutoLens `test_simulate_and_fit_imaging.py`. All fail on the old code except the offset-only and untransformed cases, which were never broken.
- trap: an offset that puts a sub-pixel exactly on a profile centre gives a small non-zero chi-squared from rounding at the singular centre.
- release note: data simulated on rotated or skewed grids, or shifted with `grid -= x`, must be simulated again, including the `dataset_offsets` examples in both workspaces.

## Original prompt

# `SimulatorImaging` silently ignores the rotation of the grid it is given

Type: bug
Target: PyAutoArray
Repos:
- PyAutoArray
- PyAutoGalaxy
- PyAutoLens
- autolens_workspace
Themes:
- multi-band
- simulation
Difficulty: small
Autonomy: supervised
Priority: high
Status: formalised
Consequence: judge
Witness: a unit test simulates a lens on a grid with offset (0.037, -0.052)" and roll 20 degrees and fits it with the matching `DatasetModel`; chi-squared per pixel is in [0.9, 1.1], and fitting with zero roll gives > 1.5. It fails on main.
Review-minutes: 15
Unattended: ready
Lane: any
Epic: joint-inversion
Filed: 2026-12-22
Issued: 2026-12-22

`SimulatorImaging.via_tracer_from(tracer, grid=grid.subtracted_and_rotated_from(offset, angle))` returns data with the offset
applied and the rotation dropped, with no warning. `Grid2D.padded_grid_from` rebuilds a uniform grid from the mask: the offset
survives because it is held in the mask's origin, the rotation (and any `grid_linear_map`) does not.

Measured 2026-12-22 on PyAutoLens main 38df3eb94 (0.1" pixels, peak S/N 50), chi-squared per pixel of the true lens model:

| Simulated with | Fitted with | chi2 / N |
|---|---|---|
| offset + roll 20 | offset + roll 20 | 8.73 |
| offset + roll 20 | offset only | 1.01 |
| roll 20 | roll 20 | 8.77 |
| roll 20 | nothing | 1.01 |

Padding first and transforming the padded grid gives 1.01 for the true transform, so the fit side (`DatasetModel`) is right.

Affected: anything that simulates on a rotated grid, including `autolens_workspace`
`scripts/multi_dataset/features/dataset_offsets/simulator.py` (roll of 1.5 degrees), and the recipe in the joint-inversion
design note's D8.

`grid -= offset` loses the offset as well (chi2 / N 17.8 for the true offset, 0.99 for none), because it does not move the mask's
origin. The `dataset_offsets` example does both, so its data has neither its offset nor its roll.

Fix, prototyped: `padded_grid_from` recovers the grid's affine transform (shift, roll, linear map) from its coordinates and
applies it to the padded grid; a uniform grid is returned exactly as before; a grid which is not affine raises. No API change,
and every caller is fixed. chi2 / N of the true transform becomes 0.99 for offset + roll, a linear map and `grid -= 0.1`.
