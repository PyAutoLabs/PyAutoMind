- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/893

Joint inversion phase 2a (PyAutoGalaxy): `ag.FitImagingJoint`, `ag.AnalysisImagingJoint`,
`ag.ResultImagingJoint` and `ag.VisualizerImagingJoint`, built on phase 1's `aa.JointInversion`.

- `GalaxiesToInversion(..., preloads=None)` builds the mapper onto a given mesh; a relocated-mesh
  preload passes `relocate_mesh_grid=False` (D7b).
- `FitImaging(..., preloads=None, inversion=None)` lets a per-dataset fit show the joint solution; its
  `log_evidence` then raises naming `FitImagingJoint.log_evidence` (D10).
- `FitImagingJoint` builds and relocates the reference dataset's mesh once, combines every dataset's
  inversion in one `aa.JointInversion`, and computes one evidence. `AnalysisImagingJoint` takes
  `af.Collection(datasets=af.Collection(...))`, runs `resolve_setup`, the R5.1/R5.2 check and a static
  `JointSolvePlan` in `modify_before_fit`, shares the reference mesh, saves `dataset_<i>.fits` +
  `band_list.json`, and registers its JAX pytree. Delaunay meshes only; rectangular raises.
- Single-dataset behaviour unchanged.

Witness: N = 1 joint equals `AnalysisImaging` with relative difference 0.0 (numpy and jitted JAX) for
pixelized, linear-light and parametric models; a 3-exposure Delaunay fit matches the stacked
mapping-matrix reference (evidence 4.9e-15 relative); two bands equal the sum of separate fits to 1e-10;
R5.1/R5.2 violations raise naming the prior path. PyAutoGalaxy imaging+galaxy+analysis 450 passed,
PyAutoLens dependants 661 passed. CI green. Merged by the human's /prm, 2026-12-19 (Consequence judge).

Epic `joint-inversion`: phase 2a done; next is 2b (PyAutoLens).

- issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/892
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/893

## Original prompt

# Joint inversion phase 2a: joint Fit, Analysis, Result and visualizer in PyAutoGalaxy

Type: feature
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Themes:
- multi-band
- pixelization
- jax-compile
- visualization
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: PyAutoGalaxy unit tests show that `ag.AnalysisImagingJoint` with one dataset returns the same figure of merit as `ag.AnalysisImaging` (≤ 1e-10 relative, numpy; ≤ 1e-8 JAX), that a 3-exposure joint pixelized fit equals the phase 1 stacked-mapping-matrix reference, and that R5.1/R5.2 violations raise naming the prior path.
Review-minutes: 30
Unattended: ready
Verified: 2026-12-18 c34b7131 (PyAutoGalaxy)
Lane: any
Epic: joint-inversion
Phase: 2a
Filed: 2026-12-11

Phase 2a of the `joint-inversion` epic (`draft/feature/autoarray/joint_inversion_epic.md`). Phase 2 is split into 2a PyAutoGalaxy, 2b PyAutoLens and 2c autolens_workspace_test, issued in that order, one PR each. Read the design note's D3, D7, D7b, D8, D9, D10, D11, D11b, D12 and its "Locked API sketch" before planning. The design note is at https://github.com/PyAutoLabs/PyAutoArray/issues/733#issuecomment-7626706949 and was signed off by the human on 2026-12-11 (proposals P1–P5 accepted; multi-wavelength adapt image = reference band).

## Scope

Add the joint Fit, Analysis, Result and visualizer for galaxies (no lensing), and the mapper-onto-a-given-mesh path that PyAutoGalaxy lacks today (`galaxy/to_inversion.py:565-582` builds its inversion without preloads).

## Locked decisions implemented

- **D3.** `ag.FitImagingJoint`, `ag.AnalysisImagingJoint`, `ag.ResultImagingJoint` and `ag.VisualizerImagingJoint`.
  - The model is `af.Collection(datasets=af.Collection(*per_dataset_models))`, with priors shared by identity.
  - `modify_before_fit` runs `resolve_setup`, then `joint_model_check`, then builds `self.solve_plan` (static; the route is fixed here).
  - R5.1: the reference `dataset_model` transform must be fixed at identity.
  - R5.2 (galaxy form): light, mesh and image-mesh priors must be the same object within a band. Regularization priors likewise.
  - `shared_state_from` always returns the reference mesh (R4b, P4).
- **D7 / D7b.**
  - The reference dataset (`reference_index`, default 0) builds the image-plane mesh from its mask and adapt image.
  - The mesh is relocated once against the reference border and passed to every dataset through `PreloadsImaging(source_plane_mesh_grid=..., source_plane_mesh_grid_relocated=True)`.
  - `GalaxiesToInversion` gains `preloads` and passes `relocate_mesh_grid=False` to `mesh.interpolator_from` (`galaxy/to_inversion.py:489`) when the mesh arrives relocated.
  - The Delaunay family only. Rectangular meshes raise.
  - Masks: warn when a transformed mask border extends more than one native pixel beyond the reference's.
- **D9.** The band's reference dataset supplies `H` and the adapt image.
- **D10.**
  - Per-dataset `FitImaging` built with the matching `InversionJointView`; per-dataset `log_evidence` raises.
  - `save_attributes` writes `dataset_<i>.fits` and `band_list.json`.
  - One resolved `setup` is applied to every dataset (one backend).
- **D11.** `VisualizerImagingJoint` writes, with fit-type cues in legends only:
  - `dataset_<i>/fit.png`;
  - `joint_source.png`;
  - `footprints.png`;
  - `inversion_joint.png`.
- **D11b.** Datasets are a Python loop under JAX. Register `FitImagingJoint` pytrees as `AnalysisImaging` does today.

## Files

New:
- `autogalaxy/imaging/model/joint/{__init__,analysis,fit,result,visualizer,model_check}.py`
- exports in `autogalaxy/__init__.py`

Changed:
- `autogalaxy/galaxy/to_inversion.py` (preloads, the relocate flag)
- `autogalaxy/imaging/fit_imaging.py` (accept an injected inversion view)
- `autogalaxy/abstract_fit.py`, only if the view needs a hook

## Tests

1. N = 1 joint equals `AnalysisImaging`, numpy and JAX.
2. A 3-exposure Delaunay joint fit equals the stacked mapping-matrix reference built from the same mappers.
3. Two bands with no cross regularization equal the sum of two single fits on the shared, once-relocated mesh.
4. R5.1 / R5.2 violations raise. Mismatched meshes raise. Per-dataset `log_evidence` raises with the pointer to the joint fit.
5. `modify_before_fit` sets a plan with no arrays. A jitted likelihood does not retrace across parameter values.
6. The visualizer writes the four figures in test mode.

## Out of scope

PyAutoLens classes (2b); workspace scripts (2c); colour regularization (phases 5–6); rectangular meshes; the aggregator (2b does it for both libraries); a free per-dataset flux scale.
