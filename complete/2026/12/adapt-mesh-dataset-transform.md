## adapt-mesh-dataset-transform
- issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/900
- completed: 2026-12-22
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/901
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/959
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/901
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/959
- summary: fits reloaded by the aggregator, and fits returned by `jax.jit(fit_from)`, move the image-plane mesh with the fit's `dataset_model`; live fits apply `grid_linear_map` to the mesh.
- trap: `copy.deepcopy` of a galaxy keeps its identity, so it does not exercise the lookup by path; tests need a second model instance.
- not fixed: `AnalysisInterferometer` ignores `dataset_model` — `draft/bug/autogalaxy/analysis_interferometer_ignores_dataset_model.md`.
- release note: evidences of reloaded Delaunay-type fits with an offset or rotation were wrong, as were live fits using `grid_linear_map`. Search likelihoods with only an offset or rotation were right.

## Original prompt

# Reloaded and jitted fits use an untransformed mesh when the dataset has an offset or rotation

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
Witness: a unit test in each of PyAutoGalaxy and PyAutoLens saves a Delaunay fit with a fixed offset and roll, rebuilds it with `FitImagingAgg` and gets the live log evidence to 1e-8 relative; the fit returned by `jax.jit(fit_from)` agrees with numpy for a fixed and a free offset; a `grid_linear_map` moves the mesh. All fail on main.
Review-minutes: 15
Unattended: ready
Lane: any
Epic: joint-inversion
Filed: 2026-12-22
Issued: 2026-12-22

Diagnosis corrected 2026-12-22 (the first version blamed a missing argument only). `AdaptImages` holds each image-plane mesh
twice: keyed by galaxy, moved into the reference frame, and keyed by galaxy path, never moved. When a fit's galaxies are not the
objects the first dictionary was keyed by, `image_plane_mesh_grid_for_galaxy` falls back to the second, so the mesh stays in the
dataset's own frame while `FitDataset.grids` moves the data grid. This happens:

- in `FitImagingAgg`, PyAutoGalaxy and PyAutoLens (table below);
- in the fit returned by `jax.jit(analysis.fit_from)`: log evidence 3311.779 against 3294.769 for the numpy fit, mesh 1.1" out.

Likelihoods evaluated during a search use the first dictionary, so an offset or rotation is right there. Separately,
`updated_via_instance_from` never applies `DatasetModel.grid_linear_map` to the mesh (0.155" out in the test case), which does
affect the live likelihood of an `AnalysisImaging` with a linear map. Releases 2026.12.20.1 and 2026.12.22.1 have `grid_linear_map`, so they are affected.

Fix, prototyped (the PyAutoGalaxy and PyAutoLens suites it touches pass): the fits give `GalaxiesToInversion` /
`TracerToInversion` their `dataset_model`, the fallback transforms the mesh with it, and both routes use
`DatasetModel.transformed_grid_from`.

Measured 2026-12-22 on main, offset (0.037, -0.052)" and roll 20 degrees, Delaunay source:

| Library | Transform | live log evidence | rebuilt |
|---|---|---|---|
| PyAutoLens | none | 3336.518 | 3336.518 |
| PyAutoLens | offset + roll | 3294.408 | 3311.550 |
| PyAutoGalaxy | none | 1896.656 | 1896.656 |
| PyAutoGalaxy | offset + roll | 1674.866 | 1870.363 |

`al.agg.FitImagingJointAgg` is right; use it as the reference.
