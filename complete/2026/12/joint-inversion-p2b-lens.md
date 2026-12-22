Joint inversion phase 2b (PyAutoLens): `al.FitImagingJoint`, `al.AnalysisImagingJoint`,
`al.ResultImagingJoint`, `al.VisualizerImagingJoint` and `al.agg.FitImagingJointAgg`, on top of phase 2a.

- The source mesh is traced and relocated once, from the reference dataset, and shared by every dataset (D7b).
- R5.2 in full: mass, shear and redshift priors must be the same in every dataset, or the fit raises.
- P1 (commit bba187d18): a `shared_preloads` factor graph with a Delaunay mesh no longer relocates the lead's
  mesh for each factor. This changes non-lead factors' evidences and NEEDS A RELEASE NOTE (draft text in that
  commit's message).
- `FitInterferometer` carries the relocated flag, so an interferometer factor maps onto the joint fit's mesh.
  If an interferometer leads the graph, its own mesh points can still differ from the joint fit's.

Witness: one dataset equals `al.AnalysisImaging` in numpy and JAX; three exposures with offsets and roll equal one
stacked inversion to 4e-15; unshared mass, shear or redshift raises; mismatched meshes raise; the aggregator
rebuilds the log evidence within 1e-10. Not tested: sparse-operator and GPU routes, the aggregator on a factor
graph, realistic data sizes.

Built in a cloud session without an issue or an `active.md` row; reviewed in a later attended session. That review
found a clash with PyAutoLens#958 (a subhalo's centre was ray-traced twice with a positions likelihood): one test
read the traced centre from the instance. Fixed in 4c6ff7e50; both merged by the human's /prm, 2026-12-22
(Consequence judge). With #958 in, the joint analysis's own `log_likelihood_penalty_from` override is redundant
but harmless.

Epic `joint-inversion`: phase 2b done; next is 2c (autolens_workspace_test).

- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/957
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/957

## Original prompt

# Joint inversion phase 2b: joint Fit, Analysis, Result, aggregator and R5 enforcement in PyAutoLens

Type: feature
Target: PyAutoLens
Repos:
- PyAutoLens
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
Witness: PyAutoLens unit tests show that `al.AnalysisImagingJoint` with one dataset equals `al.AnalysisImaging` (≤ 1e-10 numpy, ≤ 1e-8 JAX); that a per-dataset mass prior raises (R5.2); that mismatched meshes raise; and that `FitImagingJointAgg` rebuilds the max-likelihood joint fit from an output folder.
Review-minutes: 30
Unattended: ready
Lane: any
Epic: joint-inversion
Phase: 2b
Filed: 2026-12-11

Phase 2b of the `joint-inversion` epic (`draft/feature/autoarray/joint_inversion_epic.md`). Phase 2 is split into 2a PyAutoGalaxy, 2b PyAutoLens and 2c autolens_workspace_test, issued in that order, one PR each. Read the design note's D3, D7, D7b, D8, D9, D10, D11, D11b, D12 and its "Locked API sketch" before planning. The design note is at https://github.com/PyAutoLabs/PyAutoArray/issues/733#issuecomment-7626706949 and was signed off by the human on 2026-12-11 (proposals P1–P5 accepted; multi-wavelength adapt image = reference band).

## Scope

The lensing classes on top of 2a, the aggregator, and the D7b relocation rule inside `TracerToInversion`.

## Locked decisions implemented

- **D3.** `al.FitImagingJoint`, `al.AnalysisImagingJoint`, `al.ResultImagingJoint` and `al.VisualizerImagingJoint`, subclassing 2a where the shape allows.
  - R5.2 in full: every prior under a mass profile, shear or galaxy redshift must be the same prior object in all `datasets[i]`.
  - Positions likelihoods apply to the reference fit only.
  - `ResultImagingJoint` exposes `max_log_likelihood_fit`, `max_log_likelihood_tracer_list`, `fit_list`, `source_reconstruction_dict` and `adapt_images_list`.
- **D7b.** `TracerToInversion.traced_mesh_grid_pg_list` (`lens/to_inversion.py:349-404`) and `mapper_galaxy_dict` (`:405-489`) pass `relocate_mesh_grid=False` when `preloads.source_plane_mesh_grid_relocated` is set. `FitImaging._preloads_scoped` (`imaging/fit_imaging.py:136-154`) carries the new field through.
- **D10.** A `FitImagingJointAgg` in `autolens/aggregator/` (for PyAutoGalaxy too, in its own module only if the human asks) reads `dataset_<i>.fits` and rebuilds through `FitImagingJoint`.
- **P1 (only if the human confirmed it at the phase 0 sign-off).** `AnalysisImaging.shared_state_from` (`imaging/model/analysis.py:162-200`) exports the once-relocated mesh with `source_plane_mesh_grid_relocated=True`, so `shared_preloads` factor graphs stop relocating the lead's mesh per factor (the E2 fix). This changes the numbers of non-lead factors, so it needs a release note. If P1 was not confirmed, leave `shared_preloads` unchanged.

## Files

Changed:
- `autolens/lens/to_inversion.py`
- `autolens/imaging/fit_imaging.py`
- `autolens/imaging/model/analysis.py` (P1 only)

New:
- `autolens/imaging/model/joint/{__init__,analysis,fit,result,visualizer}.py`
- `autolens/aggregator/fit_imaging_joint.py`
- exports in `autolens/__init__.py`

## Tests

1. N = 1 joint equals `AnalysisImaging`, numpy and JAX.
2. A 3-exposure joint with offsets and roll equals the stacked reference.
3. R5.2 mass, shear and redshift violations raise. R5.1 raises. Mismatched meshes raise.
4. The joint analysis leads a `FactorGraphModel` with an `AnalysisInterferometer` factor, and the interferometer fit maps onto the exported mesh.
5. The aggregator round trip.
6. P1 only: non-lead `shared_preloads` mesh vertices equal the lead's.

## Out of scope

Workspace scripts (2c); SLaM wiring (phase 7); colour (phase 6); the `DatasetModel` linear map (1b).
