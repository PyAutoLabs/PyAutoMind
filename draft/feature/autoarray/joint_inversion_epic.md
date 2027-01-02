# Joint inversions across datasets — same-wavelength multi-image and multi-wavelength with colour regularization

Type: feature
Target: PyAutoArray
Repos:
- PyAutoArray
- PyAutoGalaxy
- PyAutoLens
- PyAutoReduce
- autolens_workspace
- autolens_workspace_test
- autolens_profiling
- autolens_inference
- autolens_visualization
- PyAutoPulse
- PyAutoInsight
- PyAutoEyes
- euclid_strong_lens_modeling_pipeline
Themes:
- multi-band
- pixelization
- visualization
- profiling
Difficulty: too-large
Autonomy: human-required
Priority: normal
Status: campaign map — phases route through /start_dev one at a time; this file is never issued itself and nothing here is bulk-issued
Consequence: judge
Review-minutes: 30
Unattended: needs-slicing
Lane: any
Epic: joint-inversion
Filed: 2026-12-11

## Brief

Today every inversion takes exactly one dataset. Several datasets of one lens
are fitted as one `AnalysisFactor` each in a `FactorGraphModel`, which sums
per-factor likelihoods, so there are N source reconstructions and never one.
The only thing imaging factors can share is the source-plane mesh geometry
(`AnalysisImaging(shared_preloads=True)`, PyAutoLens#599, July 2026).

This epic adds the joint linear solve, in two forms that one class covers:

- **Same wavelength, several exposures, one source.** The datasets share their
  linear parameters, so the per-dataset blocks are summed: `F = Σ F_i`,
  `D = Σ D_i`, one `H`, one solution `s`, one pair of log-determinants. The
  system stays the size of a single-dataset inversion.
- **Several wavelengths, one source reconstruction per band, coupled by a
  colour regularization.** Each band keeps its own parameters, so the blocks
  sit side by side and the coupling fills the off-diagonal of `H`.
- **Mixed.** Several exposures per band: sum within a band, couple between
  bands.

Each new likelihood then takes the full lifecycle: library visualizer,
`autolens_visualization` and an Eyes review, `autolens_profiling` → Pulse,
`autolens_inference` → Insight.

The driver is real data: per-exposure HST F814W frames from PyAutoReduce,
F814W + F160W, and Euclid VIS + NISP.

## What already exists (surveyed 2026-12-11)

Earlier plans:

- **PyAutoLens#14 (2018), "Notes on Modeling Multiple Images of the same
  Lens".** One source plane per image on one pixelization, block `F_all` and
  `D_all`, and an `H_all` whose off-diagonal blocks regularize the same source
  pixel across planes. Asks whether the regularization coefficient can vary
  with wavelength.
- **`draft/feature/autoarray/multiwavelength_inversion.md` (2026-04-27,
  placeholder).** One inversion per dataset, then a class that takes the list
  and builds a combined `curvature_reg` matrix, with cross-dataset terms added
  to the regularization; likelihood via an overridden `CombineAnalysis`.
  **Superseded by this epic** — its core idea (build per dataset, combine
  afterwards) is kept; its Analysis half is stale because `CombinedAnalysis`
  no longer exists in PyAutoFit. Retiring that file is the human's call.
- **PyAutoLens#599 (2026-07-10, shipped).** Shared source-plane Delaunay mesh
  across exposures; design decision D2 deferred the literal joint solve to a
  follow-up prompt `multi_joint_stack_inversion`, which was never written.
  This epic is that follow-up, widened.
- **`Science/active/euclid_detailed/wiki/project/2026-12-08-exposure-level-modelling-plan.md`
  (2026-12-08, live).** Joint lens modelling on the individual Euclid VIS
  exposures (2–8 long exposures per lens). Its phase 0 and phase 1 are done
  with today's library (a factor graph, separate reconstructions); its
  **phase 2 is this epic's phases 1–2** (a `JointInversion`, an
  `AnalysisImaging` holding N datasets, a per-dataset linear astrometric map)
  and its phase 3 science runs wait on it. Found after this epic was filed;
  its measured findings are recorded as E1–E7 below.

Code state (PyAutoArray paths under `autoarray/`):

- `inversion/inversion/factory.py:50` `inversion_from(dataset, linear_obj_list, …)`
  and `abstract.py:28` take one dataset, one PSF, one noise map.
- `H` is `block_diag` over linear objects (`abstract.py:338-350`) and the
  log-det of `H` assumes block-diagonal blocks (`abstract.py:1279-1316`).
  Each regularization class sees a single linear object
  (`regularization/abstract.py:218-289`). Nothing couples two mappers.
- No Fit or Analysis takes a list of datasets. `FactorGraphModel`
  (`autofit/graphical/declarative/collection.py:462-516`) sums factors and
  forwards the first non-`None` `shared_state_from`.
- `PreloadsImaging` carries only the image-plane and source-plane mesh grids;
  `TracerToInversion` (`autolens/lens/to_inversion.py:327-379`) can build a
  dataset's mapper onto a mesh it is given.
- `aa.DatasetModel` gives a per-dataset `grid_offset` (arcsec) and
  `grid_rotation_angle` (degrees, counter-clockwise about the offset point),
  applied to the lp, pixelization and blurring grids
  (`fit/fit_dataset.py:186-212`).
- PyAutoGalaxy's analyses have no shared-preloads support.
- The Euclid pipeline fits bands one at a time (the SED chain); nothing is
  joint.

## Design rules approved by the human (chat, 2026-12-11)

These are settled. Phase 0 works out the detail under them; it does not
reopen them.

**R1 — Combine after build.** Each dataset's `F_i`, `D_i`, `H_i` is built with
the existing code and combined afterwards, so the joint inversion is
independent of the mapping, sparse and numba paths and each dataset uses its
own fastest route.

**R2 — One class, two operations.** Blocks whose parameters are shared are
summed; blocks whose parameters differ are placed side by side and may be
coupled. Same-wavelength, multi-wavelength and mixed fits are the same class
with different linking.

**R3 — One joint Analysis owns the dataset list.** It takes a `Collection` of
per-dataset models with shared priors, so the per-band prior idiom of the
factor graph is kept and no PyAutoFit change is expected. It sits in a
`FactorGraphModel` as one factor. Carrying a joint solve through
`shared_state_from` was rejected in #599 D2(c) and stays rejected.

**R4 — Shared preloads.** Inside a joint inversion the `shared_preloads` flag
has no job: sharing the mesh is a requirement, not an option. What is kept:
(a) the internal path that builds a mapper onto a given mesh, which the joint
Analysis reuses; (b) cross-type and datacube factor-graph fits, where a joint
imaging group may act as the lead factor and export its mesh; (c) the parity
check in R7. Whether the imaging flag is retired is decided after phase 6.

**R5 — Mesh alignment.** The mesh is never transformed. Every dataset is
brought into one reference frame in the image plane, and the mesh is a
function of the lens model and the reference dataset only.

1. One reference dataset defines the frame; its offset and rotation are zero
   by construction and the lens model's centres are defined in that frame.
2. One mass model traces every dataset (lensing is achromatic). Per-dataset
   freedom is limited to light, regularization and the dataset transform; the
   joint Analysis refuses anything else.
3. Alignment is `aa.DatasetModel` per dataset. Data, noise map and PSF stay in
   native pixels; nothing is resampled.
4. Offsets are fixed by default from PyAutoReduce `target_pixel` differences,
   optionally free with Gaussian priors at the registration residual. Rotation
   comes from the WCS roll and stays fixed.
5. The joint inversion checks that every mapper points at the same mesh object
   before it sums or couples, and raises otherwise.
6. A convention witness: one source simulated into two datasets with a known
   shift and roll. The correct transform must recover the unshifted evidence;
   a flipped rotation sign must visibly fail.

**R6 — Structure-aware solve.** The joint inversion never builds a big matrix
by default. Each set of linked parameters is a block; an edge joins two blocks
only where a colour regularization couples them; the connected groups are
independent systems and the evidence is the sum over groups.

| Situation | Built | Solved |
|---|---|---|
| Same wavelength, N exposures | `F = Σ F_i`, `D = Σ D_i`, one `H`; no stacking | one system of the usual size |
| Several bands, no colour regularization | per-band blocks only | N independent systems, batched on GPU when block sizes match |
| Several bands, colour regularization | per-band blocks plus the coupling | one coupled system per connected group |
| Partly coupled | per group | one solve per group |

`F` stays block-diagonal across bands; only `H` gains off-diagonal blocks, and
for a same-pixel penalty those are diagonal. Coupling only adjacent bands
gives a block-tridiagonal system whose cost grows linearly with the number of
bands. Three routes ship first (summed, independent, dense coupled); the
block-tridiagonal route is added when profiling shows the dense solve is the
bottleneck, and the result is written up as setup guidance the assistant can
apply.

The route is fixed by the model, not by parameter values: whether a colour
regularization object is present decides it when the Analysis is built, so
JAX sees fixed shapes and a coefficient sampling near zero never switches
route mid-fit.

**R7 — Every route gives the same evidence.** The dense coupled route at zero
coupling must match the independent route, the block route must match the
dense one, and the zero-coupling joint fit must reproduce today's
`shared_preloads` factor-graph likelihood to machine precision.

**R8 — Visualization and Eyes are explicit.** New library figures (the joint
source beside per-exposure residuals; per-band reconstructions on the common
mesh, colour-ratio maps and an RGB composite; every dataset's footprint drawn
in the reference frame), one `autolens_visualization` folder per new
likelihood, and a human Eyes review that gates each likelihood before its
profiling and inference campaigns. Fit-type cues go in legends only.

**R9 — Order and scope.** Same wavelength first. PyAutoGalaxy parity is in
scope from the start. Cross-channel regularization for interferometer
datacubes uses the same machinery and is out of scope.

## Findings from the euclid_detailed exposure plan (added 2026-12-11)

Measured in that project on real VIS exposures. They are inputs to phase 0;
where one changes a rule above, the change is the session's proposal and the
human confirms it in the phase 0 sign-off.

- **E1 — The summed solve already works by hand.**
  `Science/scratch/exposure_joint_inversion/test_shared.py`: two simulated
  exposures, offset and rotated 20 degrees, shared Delaunay mesh, summed
  curvature matrices and data vectors, one solve.
- **E2 — Border relocation breaks the shared mesh.** With `shared_preloads`
  and border relocation on (the default), mesh vertices still differ between
  exposures (49 of 362 in the test). Proposed addition to R5: the mesh is
  relocated once, against the reference dataset's border, or not at all; each
  dataset's data grid still relocates on its own.
- **E3 — A rigid offset plus rotation is not enough for native VIS pixels.**
  The pixels are not square or orthogonal and differ between exposures. A best
  rigid map leaves 0.05–0.3 px across a 201-px cutout within one observation
  and 1.1–2.8 px between observations; adding anisotropic `pixel_scales`
  reaches a median 0.075 px within 3 arcsec; a full affine reaches 0.014 px or
  better. Proposed change to R5.3–R5.4: `DatasetModel` gains a per-dataset
  linear map (2×2 plus offset) applied to every grid, from the WCS Jacobian at
  the lens. The rigid map is adequate for parameter recovery and matters for
  evidence comparisons.
- **E4 — Shared amplitudes need one flux scale.** Exposures carry their own
  zero points and pixel areas (up to 3 % apart); whole observations can differ
  by 12 %. The project's loader rescales to one zero point before fitting.
- **E5 — The conventions have been checked once on real astrometry.**
  `scripts/exposure_imaging_selftest.py` in that project: the true model
  through `FitImaging` + `DatasetModel` gives chi-squared per pixel of
  0.96–1.07 in every exposure; negating the rotation or the offset, or
  dropping the up-down flip, gives 1.2–18. This is the model for the R5.6
  witness.
- **E6 — Per-dataset convolution.** The standard over-sampled convolution with
  a native effective-PSF stamp applies the pixel box twice (11–12 % core
  residuals); a "deboxed" 3× kernel reaches about 2 %. The joint Analysis must
  let each dataset keep its own convolution scheme.
- **E7 — Cost and JAX shape.** Masks differ in pixel count, so exposures are a
  Python loop and compile time grows with N (3–8 is acceptable). On an A100
  the factor-graph fit of 8 exposures costs 4–6 ms per likelihood (21 ms
  deboxed) against 0.8 ms for the mosaic; JAX on CPU scales poorly.

## Open for phase 0

Recommendations are the session's; the human decides.

- **Colour regularizer form.** A plain difference between bands penalises
  colour. Recommended: a scaled difference with one free flux scale per band.
  Alternative: a small set of SED templates (a different model class).
- **Mesh adapt image in the multi-wavelength case.** A mesh adapted to one
  band can under-resolve the source in another; a combined adapt image may be
  needed. Masks should cover the same sky footprint in the reference frame.
- **Registration inputs.** Whether the PyAutoReduce manifest records each
  frame's roll relative to the reference, and whether a rigid offset plus roll
  is accurate enough across a cutout or residual distortion matters at the
  0.1 pixel level.
- **Positive-only solver on a coupled system.** No block shortcut is known;
  this is expected to be the expensive case and needs measuring early.
- Naming, the linking API, the joint Fit / Analysis / Result shape, which
  adapt image defines `H` in the summed case, and the lifecycle vocabulary
  (likelihood family names, reference instrument, Pulse and Insight entries).

## Phase 0 sign-off (human, chat, 2026-12-11)

The design note (https://github.com/PyAutoLabs/PyAutoArray/issues/733#issuecomment-7626706949)
was accepted as it stands ("all is good"), with one decision made explicitly.
The rules above are amended as follows; where this section and an earlier one
disagree, this section wins.

- **R5, added (P1).** The mesh is relocated once, against the reference
  dataset's traced border; each dataset's data grid still relocates against
  its own. Today's `shared_preloads` factor graph takes the same fix, which
  changes the numbers of non-lead factors and needs a release note.
- **R5.3–R5.4, amended (P2).** `DatasetModel` gains a 2×2 linear map `L`, with
  `p_ref = R(θ) L (p − o)`: `o` from `target_pixel`, `L` from the WCS Jacobian
  at the lens, `θ` an optional residual roll fixed at 0 by default. Phase 1b.
- **R7, first clause, corrected (P3).** "Dense coupled at zero coupling equals
  independent" is exact only for positive-definite `H_b`. For intrinsic
  schemes (Constant, Adapt) the coupled evidence tends to minus infinity as
  `½(B−1) ln μ` when `μ → 0`. The witness is zero-coupling parity with
  positive-definite schemes plus the grounded pseudo-determinant identity
  against eigenvalues for intrinsic ones.
- **R4b, added (P4).** If a non-joint factor leads a factor graph, the joint
  analysis uses its mesh and that dataset becomes the reference frame.
- **Phasing (P5).** Phase 1b (the linear map), phase 2 split into 2a, 2b, 2c,
  a rectangular-mesh item before phase 8, and a PyAutoReduce manifest item.
- **Multi-wavelength adapt image: the reference band.** Decided by the human:
  "develop around a reference band for now but have an issue somewhere for
  doing a combined image". The combined image is filed as
  `complete/2026/12/joint-inversion-p8d.md` (phase 8d).
- **Accepted recommendations.** Colour regularizer: the scaled same-pixel
  difference, chain coupling in the user's band order, one shared coefficient.
  Summed-case `H`: from the band's reference dataset. Names: `JointInversion`,
  `AnalysisImagingJoint`, lifecycle variants `multi_dataset/delaunay_joint`
  and `delaunay_joint_colour` (no Pulse contract change), Euclid as the
  reference instrument. Multi-wavelength profiling pair: HST F814W + WFC3/IR
  F160W. Per-dataset flux scale: fixed in phase 1b, free later. Phase 1b
  before the `euclid_detailed` phase 3 runs. A block-structured positive-only
  solve: decided after the phase 5 cost measurement.
- **Scope finding.** Only the Delaunay family can be built onto a given mesh
  today; phases 1–4 cover Delaunay only.
- **Still open.** Retiring `draft/feature/autoarray/multiwavelength_inversion.md`
  (the human's call; no lifecycle command retires a draft).

## Phases

One at a time, library first, one issue per repo per phase. Prompts exist for phases 1, 1b, 1c, 2a–2c, 7b and 8d (written at the phase 0
sign-off); each later prompt is written when its predecessor nears shipping.

| Phase | Work | Repos | Witness | Size |
|---|---|---|---|---|
| 0 | Design note: maths, API, naming, the open questions above | none (design only) | a decision with rationale for every phase-0 question posted on the issue, human sign-off, phase 1 and 2 prompts written | small, human-heavy |
| 1 | Joint inversion: summed case, solve planner with the summed and independent routes | PyAutoArray | N = 1 equals the existing inversion to machine precision; N summed exposures equal one inversion on the stacked mapping matrix; independent route equals the sum of single evidences | medium |
| 1b | `DatasetModel` linear map, fixed flux scale, `from_wcs` | PyAutoArray | `None` map bit-identical to today; `from_wcs` matches astropy; skewed-map witness | small |
| 1c | Per-frame Jacobian and roll in the frames manifest | PyAutoReduce | manifest v3 carries both; Jacobian matches astropy on a cutout | small |
| 2a | Joint Fit, Analysis, Result and visualizer | PyAutoGalaxy | N = 1 equals `AnalysisImaging`; 3-exposure fit equals the phase 1 stacked reference | medium |
| 2b | Lensing classes, aggregator, R5 enforcement, relocate-once in `TracerToInversion` | PyAutoLens | N = 1 parity; per-dataset mass prior raises; mismatched meshes raise | medium |
| 2c | Parity script, shift-and-roll witness, compile and call timings | autolens_workspace_test | numpy + JAX parity in smoke; the R5.6 witness | medium |
| 3 | `same_wavelength` examples; simulators with dithers and roll | autolens_workspace | examples run in smoke and reconstruct one source | medium |
| 4 | Lifecycle, same wavelength: 4a figures + Eyes review, 4b profiling → Pulse, 4c inference → Insight | autolens_visualization, PyAutoEyes, autolens_profiling, PyAutoPulse, autolens_inference, PyAutoInsight | Eyes review passed by the human; coverage cells filled; a Pulse designation; an Insight validation record | medium to large, compute |
| 5 | Cross-dataset regularization, dense coupled route, general log-determinant | PyAutoArray | R7 in full | medium to large |
| 6 | Multi-wavelength wiring, per-band parameters, colour figures | PyAutoGalaxy, PyAutoLens, autolens_workspace_test | parity script; zero-coupling fit equals the `shared_preloads` factor graph | large |
| 6r | Research (decision only): should `AnalysisImaging` become the N = 1 case of `AnalysisImagingJoint`? Fit and Inversion stay single-dataset (`complete/2026/12/joint-inversion-6r.md`) | PyAutoGalaxy, PyAutoLens (read only) | a decision signed off by the human; an implementation prompt only if "do it" | small, human decision |
| 7 | `wavelength_dependence` examples and SLaM | autolens_workspace | examples run in smoke | medium |
| 7b | Rectangular meshes from a mesh-defining grid | PyAutoArray, PyAutoLens | two offset datasets share identical rectangular pixels; one dataset bit-identical to today | medium |
| 8 | Lifecycle, multi-wavelength and mixed: 8a figures + Eyes review, 8b profiling (decides the block-tridiagonal route), 8c inference | as phase 4 | as phase 4, per likelihood | medium to large, compute |
| 8d | Combined adapt image for the multi-wavelength mesh (option; reference band stays the default) | PyAutoArray, PyAutoGalaxy, PyAutoLens | evidence and residual comparison table; the human decides the default | medium |
| 9 | Real data: Euclid VIS exposures (`euclid_detailed` phase 3, the first consumer), F814W frames, F814W + F160W, Euclid VIS + NISP | Cortex science projects, euclid_strong_lens_modeling_pipeline | recorded in Cortex, not here | separate |

Phases 0 to 4 are a self-contained first deliverable with no new science.

## Risks

- JAX compile time grows with the number of datasets (already seen in the
  multi-band factor graph).
- The positive-only solve on a coupled multi-wavelength system.
- Sign and y-flip errors in the rotation convention (R5.6 exists for this).
- Scope: each new likelihood multiplies by mesh type and by setup (JAX GPU
  dense, numba CPU sparse); phase 0 fixes one reference instrument and the
  mesh types covered first.

## Original request (verbatim)

> have we planned any multi-image or multi wavelength fitting tasks for PyAutoLens? I know we are thinking about it a lot now with the Euclid, F814W and F160W reductons but I want to fully flesh out how we are going to implement it in PyAutoArray including multi image (same wavelength) and multi wavelenght with unified regularizaiton. In the past I had a note on how to do this... I think it was about extending Inversion with a parent class InversionMulti or something, look to see if I have a plan but we'll reformulate anyway. Note that this is gonna be a big task, first getting multi image stuff in source (decide if it extends Inversion with its own Analysis objects) or if we can build it into the Analysis classes. There is both multi images same wavelength (one soruce plane multi images, but it gets complicated if they have the same PSF or not) but also multi wavelength stuf which could be multiple source planes with regularization across colors. This is gonna make there multiple new likelihood functions, which each need their own autolens_visualization, autolens_profiling and scale up to need their own Pulse, Insight entries. First work out what we have planned and size up the task.

> Is there still a need or point in the shared preload thing if we start putting images in the same Inversion? We still need to have a clear strategy for ensuing all sources use the same mesh with the right rotation and alignment. The rest of the plan looks good

> A PyAutoEyes and vosualization aspect if not in the plan is worthwhile

> The code needs to be clever in understand if there is color reguliarzation to build big matrices and if not to do it the quicker more efficient way including what systems to solve e.g. one big one or smaller ones indepedently

> I approve build the epic plan and well then have opus work on it

## Log

- 2026-12-11 — FILED. Survey of prior plans and current code, rules R1–R9
  approved in chat, phase 0 prompt written
  (now recorded in `complete/2026/12/joint-inversion-p0-design.md`).
- 2026-12-11 — Phase 0 issued as PyAutoArray#733 (prompt moved to
  its `active/` slot; record: `complete/2026/12/joint-inversion-p0-design.md`). Heart was RED at the door; the human
  authorized the development override for this design-only phase in chat.
- 2026-12-11 — Found the live `euclid_detailed` exposure-level plan
  (2026-12-08) after filing; the first survey searched Mind, Memory, Cortex
  and GitHub but not the science projects. Findings E1–E7 added; E2 and E3
  propose changes to R5 for the human to confirm at the phase 0 sign-off.
- 2026-12-11 — Phase 0 design note posted
  (https://github.com/PyAutoLabs/PyAutoArray/issues/733#issuecomment-7626706949):
  decisions D1–D13 with D7b and D11b, a locked API sketch, the test list and
  eleven numeric checks. AWAITING HUMAN SIGN-OFF on proposals P1–P5 (relocate
  the mesh once; a linear map on `DatasetModel`; R7's first clause holds only
  for positive-definite `H_b`; factor-graph lead rule; phases 1b and 2a/2b/2c
  plus a rectangular-mesh item) and ten parked items. Draft phase 1 and phase
  2 prompts and the PyAutoReduce manifest follow-up are held in
  `Science/scratch/joint_inversion_design/` until the sign-off. Finding: only
  the Delaunay family can be built onto a given mesh today; rectangular
  meshes ignore it.
- 2026-12-11 — PHASE 0 SIGNED OFF by the human in chat. Prompts filed:
  `complete/2026/12/joint-inversion-p1.md` (phase 1, merged 2026-12-18, PyAutoArray#748),
  `complete/2026/12/joint-inversion-p1b.md` (phase 1b, merged 2026-12-18, PyAutoArray#750),
  `complete/2026/12/frames-manifest-jacobian.md` (1c),
  `complete/2026/12/joint-inversion-p2a-galaxy.md` (phase 2a, merged 2026-12-19, PyAutoGalaxy#893),
  `complete/2026/12/joint-inversion-p2b-lens.md` (phase 2b, merged 2026-12-22, PyAutoLens#957),
  `complete/2026/12/joint-inversion-p2c.md`,
  `…/autoarray/joint_inversion_rectangular_mesh_defining_grid.md` (7b),
  `complete/2026/12/joint-inversion-p8d.md` (8d). Phase 0's
  witness is met. NEXT: `/start_dev` phase 1.
- 2026-12-11 — PHASE 0 CLOSED on the human's command in chat: PyAutoArray#733
  closed, record `complete/2026/12/joint-inversion-p0-design.md`. The epic
  ledger is queued in `queue.md` at the human's request, so a shift takes
  phase 1 next.
- 2026-12-12: requirements from reduce_hst_f160w (L1-L3: shared source,
  registration fitted with the lens centre pinned, 4x deboxed PSF and rotated
  non-square pixels) filed as a member for phase 9,
  `draft/feature/autoarray/joint_inversion_requirements_from_wfc3_ir_f160w.md`,
  by the human's placement in `data-reduction` phase 0 (PyAutoMind#635).
- 2026-12-16: phase 1c DONE (PyAutoReduce#135, autoreduce_workspace#24), record `complete/2026/12/frames-manifest-jacobian.md`.
  The linear map is good to 0.02 px (F160W) / 0.08 px (F814W) within 3.5", but 0.22 / 0.51 px at the corners of the default
  cutout, so phase 1b should use it near the lens only.
- 2026-12-18: phase 1 DONE (PyAutoArray#748 merged by the human's /prm, f2fc5152, pending-release), record
  `complete/2026/12/joint-inversion-p1.md`: `aa.JointInversion` with the `summed` and `independent` routes. Next: phase 1b.
- 2026-12-18: phase 1b DONE (PyAutoArray#750 merged by the human's /prm, 4453f8e5), record
  `complete/2026/12/joint-inversion-p1b.md`: `DatasetModel` fixed `grid_linear_map` + `flux_scale`, `transformed_grid_from` as the
  single transform path, `DatasetModel.from_wcs`. Next: phase 2a (`draft/feature/autogalaxy/joint_inversion_p2a_galaxy.md`).
- 2026-12-19: phase 2a DONE (PyAutoGalaxy#893 merged by the human's /prm, pending-release), record
  `complete/2026/12/joint-inversion-p2a-galaxy.md`: `ag.FitImagingJoint`, `ag.AnalysisImagingJoint`,
  `ag.ResultImagingJoint`, `ag.VisualizerImagingJoint` (Delaunay only). Next: phase 2b
  (`complete/2026/12/joint-inversion-p2b-lens.md`).
- 2026-12-19: research item 6r filed (after phase 6), from the human's review of PyAutoGalaxy#893: decide whether the single-dataset Analysis should become the N = 1 case of the joint one. The outcome is a decision, not an implementation.
- 2026-12-22: phase 2c gains a check, asked for by the human: does `FitImagingAgg` rebuild exposures with a `DatasetModel` offset correctly? Found by reading during phase 2b (PyAutoLens#957).
- 2026-12-22: phase 2b IN REVIEW: PyAutoLens#957 is open and green (built in a cloud session, no issue or `active.md` row).
  Reviewed independently: no library defect found. It clashes with PyAutoLens#958 (subhalo centre traced once): each is green
  alone, but merged together `test__positions_likelihood__subhalo_is_the_same_in_every_dataset` fails, because it reads the
  centre back from the instance. Fix the test in #957 before the second of the two merges. Next after the merge: phase 2c.
- 2026-12-22: phase 2b DONE (PyAutoLens#957 merged by the human's /prm with #958 already in main; the clashing test was fixed
  first, pending-release), record `complete/2026/12/joint-inversion-p2b-lens.md`. P1 changes `shared_preloads` Delaunay results
  and needs a release note. Next: phase 2c (`complete/2026/12/joint-inversion-p2c.md`).
- 2026-12-22: phase 2c piloted before planning. Parity is exact (numpy vs JAX and joint vs factor graph, ~1e-16). Two library
  bugs found and filed: `complete/2026/12/dataset-grid-transforms.md` (the D8 simulation recipe drops the
  roll) and `complete/2026/12/adapt-mesh-dataset-transform.md` (`FitImagingAgg` on offset fits, in both libraries).
  With the roll simulated properly the R5.6 witness holds: chi2/N 1.01, wrong conventions lose > 9000 in log evidence.

## Answers from the human
- Q55 (2026-12-17, ruling claimed, shift 2026-12-12-pm): (a) gate cleared: cluster-shared-family-tracing shipped and its PyAutoLens claim is released.
- Q56 (2026-12-17, ruling unattended, shift 2026-12-12-pm): (b) keep for an attended session: joint_inversion_epic is the epic ledger; its phases come in through the epic.
- Q57 (2026-12-17, ruling human-required, shift 2026-12-12-pm): (b) keep for an attended session: joint_inversion_epic is the epic ledger; its phases come in through the epic.

**2026-12-22 — the two bugs found piloting 2c are fixed and merged**: https://github.com/PyAutoLabs/PyAutoArray/pull/768, https://github.com/PyAutoLabs/PyAutoGalaxy/pull/901, https://github.com/PyAutoLabs/PyAutoLens/pull/959. Simulators keep a grid's shift, roll and linear map (ordinary and over-sampled PSF); reloaded and jitted fits move the mesh. Next: phase 2c, whose plan is approved. Filed separately and fixed 2026-12-24 (`complete/2026/12/interferometer-dataset-model.md`): AnalysisInterferometer ignored the `dataset_model`, which phase 6 needs if interferometer datasets carry offsets.

**2026-12-22 — phase 2c is DONE (merged)**: https://github.com/PyAutoLabs/autolens_workspace_test/pull/402. Parity exact; wrong shift and roll conventions lose over 9,000 in evidence; five-seed scatter 42, with the offset pair 16-38 below the unshifted pair for every seed. The human accepted the thresholds on 2026-12-22 (chi-squared per pixel 0.9-1.1 true, above 1.5 wrong; wrong conventions lose more than 100; offset against unshifted pair within 3 sigma = 126). Joint likelihood on a laptop CPU: about 0.2 / 0.4 / 0.6-1.0 s per call for 2 / 4 / 8 exposures. Next: phase 3 (workspace `same_wavelength`); no prompt is filed for it yet.

**2026-12-22 — phases 3 and 4a are in review**, launched by the human with "do phase 3 and 4 in auto mode".
- Phase 3: https://github.com/PyAutoLabs/autolens_workspace/pull/767 (`active/joint_inversion_p3_same_wavelength.md`). Merges only after PyAutoLens#962 and the next library release.
- Found on the way: `AnalysisImagingJoint` raised for any lens with a shared `MassField`, i.e. the workspace's way of holding a shear. Fix: https://github.com/PyAutoLabs/PyAutoLens/pull/962.
- Phase 4a: https://github.com/PyAutoLabs/autolens_visualization/pull/26 (`complete/2026/12/joint-inversion-p4a.md`), 11 figures. PyAutoEyes needs no change.
- STOPPED at the D11 gate: 4b (profiling) and 4c (inference) start only after the human's Eyes review of 4a passes. Neither has a prompt yet.
- Phase 3 evidence: a real Nautilus fit with `modeling.py` recovers the simulated lens (Einstein radius 1.6002 +- 0.0003, true 1.6; mass and shear within 1.3 sigma). Points for the 4a Eyes review are listed in autolens_visualization#26. The joint check missing fixed cosmologies was filed, and fixed 2026-12-24 (`complete/2026/12/joint-check-fixed-cosmology.md`).
- 4a Eyes review, first round (2026-12-22): the human replaced `joint_source.png` with `fit_combined.png` (one row per dataset, the one shared source at the top right) and moved the source plane to the last column of the multi-band `fit_combined` figures. https://github.com/PyAutoLabs/PyAutoGalaxy/pull/902 and https://github.com/PyAutoLabs/PyAutoLens/pull/964, which merge before autolens_visualization#26. The re-rendered figures await the second round.
- **4a Eyes review PASSED (human, 2026-12-22, second round).** The D11 gate is open: 4b (profiling) and 4c (inference) may start.
- 4a, after the pass (2026-12-22): the human asked for the overall fit too, so joint fits now also write `fit_stack.png`, the stack of every dataset in the reference frame (PyAutoGalaxy#902, PyAutoLens#964, autolens_visualization#26). Pixels are added whole with inverse-variance weights, not interpolated; bands are never stacked together, so phase 6 gets one stack per band.
- 4b IN REVIEW (2026-12-22): autolens_profiling#569, code and laptop pilots only. No RAL submits are drafted: they pin a tagged release and none contains joint fits. After the release: write the campaign submits, the human's go, the rows, then the Pulse designations.
- 4c PLANNED, not started: `active/joint_inversion_p4c_inference.md`, blocked by the autolens_inference claim (autolens_inference#90).
- `fit_stack.png` (with the shared source at the right) PASSED the human's Eyes review on 2026-12-22.
- **MERGED 2026-12-22 (human /prm):** PyAutoLens#962, PyAutoGalaxy#902, PyAutoLens#964, autolens_visualization#26 (4a DONE) and autolens_profiling#569 (4b code DONE). The library PRs are pending-release. Left of 4b: `draft/feature/autolens_profiling/joint_inversion_p4b_rows_of_record.md`. Phase 3 (autolens_workspace#767) now waits only for the release; 4c for the autolens_inference claim.
- **4c IN REVIEW 2026-12-22:** autolens_inference#92 (issue #91), code only. The five-stage chain completes in test mode on numba sparse and JAX dense, in both light modes; at the simulated lens numba sparse, JAX dense and NumPy dense give the same evidence to 6 decimals. Left: the runs of record (next library release, then the human's RAL go) and the PyAutoInsight entry that needs them.
- **4c code DONE 2026-12-22 (human /prm):** autolens_inference#92 merged. Left of 4c: `draft/feature/autolens_inference/joint_inversion_p4c_runs_of_record.md`. Everything left in phases 3 and 4 waits for the next library release.
- **Phase 5 prompt filed 2026-12-22:** `complete/2026/12/joint-inversion-p5.md`; plan put to the human. Blocked by PyAutoArray#769, which edits the same log-determinant code and assumes a block-diagonal H. Pilot: the coupled system needs a change of variables (reference band + band-to-band differences, then #769's levels); it is then accurate to 5e-13 at every coefficient tried.
- **Phase 5 plan APPROVED by the human 2026-12-22** (in its prompt). Next: start it once PyAutoArray#769 is merged.
- **Phase 5 STARTED 2026-12-22:** PyAutoArray#773. PyAutoArray#770 (#769) and PyAutoLens#965 merged the same day. The human asked for phases 5 and 6 in auto mode.
- **Phase 5 PR OPEN 2026-12-22:** PyAutoArray#774, awaiting-merge. `aa.reg.ColourDifference`, `aa.JointCoupling`, route `coupled_dense`; exact to 1e-9 against 60-digit arithmetic up to coefficients of 1e12. Timing script: autolens_workspace_developer#153.
- **Phase 6 STARTED 2026-12-22:** PyAutoGalaxy#903, PyAutoLens#967, autolens_workspace_test#403 (prompt `complete/2026/12/joint-inversion-p6.md`). Same branch name as phase 5; merges after it. `source_rgb.png` is left to phase 8a.
- **Phase 5 timing PR OPEN 2026-12-22:** https://github.com/PyAutoLabs/autolens_workspace_developer/pull/154. Laptop, one core, NumPy, busy machine: the coupled solve costs 5x (2 bands x 315 pixels) to 22x (4 x 599: 6.2 s) the independent bands. Extrapolated, 9 bands x 1250 pixels is about ten minutes a call on one core, so phase 7 should not ship a coupled 9-band CPU example before 8b decides on the block-tridiagonal route. GPU and RAL not run (human go needed).
- **Phase 6 PRs OPEN 2026-12-22:** PyAutoGalaxy#904, PyAutoLens#968, autolens_workspace_test#404. Merge order: PyAutoArray#774, PyAutoGalaxy#904, PyAutoLens#968, then autolens_workspace_test#404 and the timing script. New figure `source_colour.png`: Eyes review PASSED by the human 2026-12-22.
- **Phases 5 and 6 DONE 2026-12-22**: all five PRs merged on the human's word; the joint tests of the three libraries and `colour.py` pass on merged main (`complete/2026/12/joint-inversion-p5.md`, `complete/2026/12/joint-inversion-p6.md`). Next: 6r (the human's decision on `AnalysisImaging`) or phase 7 (workspace `wavelength_dependence` + SLaM; its examples run in smoke only after a release holding these PRs).
- **Phase 7 STARTED 2026-12-22**: https://github.com/PyAutoLabs/autolens_workspace/issues/768, stacked on phase 3's branch. The coupled solve's speed is left to a later Pulse campaign (human). 6r is being written up; the human leans to "do it".
- **Phase 7 PR OPEN 2026-12-22**: https://github.com/PyAutoLabs/autolens_workspace/pull/769 (`wavelength_dependence/pixelization.py`, `slam/joint.py`), stacked on #767; both merge after the next library release. At the true lens the I band's source error falls from 0.155 to 0.029.
- **6r written up 2026-12-22**: https://github.com/PyAutoLabs/PyAutoArray/issues/733#issuecomment-7970147626. Recommendation: keep both classes (72 of 253 lines shared; merging changes model paths, identifiers and output names). DECIDED by the human 2026-12-22: keep both (`complete/2026/12/joint-inversion-6r.md`).
- **Phase 8a STARTED 2026-12-22** (human: "Start phase 8"): https://github.com/PyAutoLabs/autolens_visualization/issues/27. 8b and 8c wait for its Eyes review (D11).
- **Phase 8a PR OPEN 2026-12-22**: https://github.com/PyAutoLabs/autolens_visualization/pull/28, with two library figure fixes it needs first: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/906, then https://github.com/PyAutoLabs/PyAutoLens/pull/971. **Eyes review PASSED (human, 2026-12-22)**: the D11 gate is open for 8b and 8c.
- **Phase 8b STARTED 2026-12-22**: https://github.com/PyAutoLabs/autolens_profiling/issues/572.
- **Phase 8c STARTED 2026-12-22**: https://github.com/PyAutoLabs/autolens_inference/issues/93.
- **Phase 8b PR OPEN 2026-12-23**: https://github.com/PyAutoLabs/autolens_profiling/pull/575. No rows of record (need a release, then the human's RAL go). Laptop numba, 2 bands, 2,680 parameters, loaded machine: coupled joint solve 35.9 s against 4.3 s independent, of which 32.6 s is the positive-only reconstruction and 2.7 s the log determinant. So a block-tridiagonal factorization would not help much at 2 bands; the solver is the target.
- **Phase 8c PAUSED 2026-12-23**: branch `feature/joint-inversion-p8c` pushed, no PR. Its JAX pilot found a library crash, filed with a tested patch as `active/joint_colour_covariance_fails_after_jax_fit.md`.
- **Phase 8c PR OPEN 2026-12-23**: https://github.com/PyAutoLabs/autolens_inference/pull/94, code only. The library crash its JAX pilot found is fixed in https://github.com/PyAutoLabs/PyAutoArray/pull/778; both must be in the release before the 8b and 8c runs of record.
- **Release 2026.12.23.1** has phases 1-6, and also the JAX colour crash (PyAutoArray#777; fix #778). NumPy/numba colour fits are not affected. It unblocks autolens_workspace#767 (smoke re-run 2026-12-23), then #769.
- **Phases 8a and 8b MERGED 2026-12-23**: PyAutoGalaxy#906, PyAutoLens#971, autolens_visualization#28, autolens_profiling#575. PyAutoArray#778 and autolens_inference#94 (8c) remain: #778 also loosens one phase 5 test tolerance which failed on some CI processors, and #94 merges after it.
- **Phase 7b MERGED 2026-12-23** (https://github.com/PyAutoLabs/PyAutoArray/pull/780, https://github.com/PyAutoLabs/PyAutoGalaxy/pull/909, https://github.com/PyAutoLabs/PyAutoLens/pull/975): the reference dataset builds a rectangular mesh once and every dataset maps onto it. `shared_preloads` fits with rectangular meshes change (release note needed). JAX/NumPy mismatch of `RectangularBilinearAdaptImage` filed as `complete/2026/12/rank-cdf-rounding-ties.md` (fixed 2026-12-24, PyAutoArray#782).
- **Phases 3 and 8c and the JAX fix MERGED 2026-12-23**: autolens_workspace#767, autolens_inference#94, PyAutoArray#778. Next: a library release holding #778, then autolens_workspace#769 (phase 7) and, with the human's RAL go, the 4b, 4c, 8b and 8c runs of record. After those: 8d, 9.
- **Phase 8d STARTED 2026-12-23**: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/910, https://github.com/PyAutoLabs/PyAutoLens/issues/976 (record `complete/2026/12/joint-inversion-p8d.md`). Pilot: the combined mesh gains 290 to 2134 in F160W log evidence for a red clump the reference band barely sees.
- **Phase 8d PRs OPEN 2026-12-23**: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/911, https://github.com/PyAutoLabs/PyAutoLens/pull/977, https://github.com/PyAutoLabs/autolens_workspace_developer/pull/155 (merge in this order). Over 8 noise seeds the combined mesh gains 1203 to 2379 in F160W log evidence on a red clump, and on the 8b source shows no change beyond the scatter of redrawing the mesh. **Decision (human)**: the guidance recommends `combine_bands=True` with each band's own regularization image; the library default stays the reference band until a full pipeline fit has tested it. Follow-ups: (1) `slam/joint.py` uses `adapt_images_list_from(combine_bands=True)`, after autolens_workspace#769 merges and a release holds 8d; (2) a full pipeline fit on the combined mesh, including residual lens light in the other bands, then revisit the library default.
- **Phase 8d MERGED 2026-12-23**: PyAutoGalaxy#911, PyAutoLens#977, autolens_workspace_developer#155 (record `complete/2026/12/joint-inversion-p8d.md`). Follow-up (1) is filed as `draft/feature/autolens_workspace/joint_inversion_combined_mesh_guidance.md`; follow-up (2), the full pipeline fit, as `draft/research/autolens_inference/joint_inversion_combined_mesh_pipeline_fit.md`.
- **Library phases COMPLETE 2026-12-23.** Left, after a library release: phase 7 (autolens_workspace#769), the 8d guidance, the 8b rows (`draft/feature/autolens_profiling/joint_inversion_p8b_rows_of_record.md`), the 8c runs (`draft/feature/autolens_inference/joint_inversion_p8c_runs_of_record.md`) and the pipeline fit. The 4b rows and 4c runs need only the human's RAL go. Phase 9 is in Cortex.
- **Phase 7 MERGED 2026-12-25**: autolens_workspace#769, after release 2026.12.25.1, which holds PyAutoArray#778 (`complete/2026/12/joint-inversion-p7.md`).
- **4b and 8b submits DRAFTED 2026-12-26**: https://github.com/PyAutoLabs/autolens_profiling/pull/590, on release 2026.12.25.1, with CPU pilots from a cloud machine. Nothing is submitted: each RAL packet needs the human's go. 8b covers two wavelengths with and without colour regularization. The Pulse campaign entry is https://github.com/PyAutoLabs/PyAutoPulse/pull/125.
- **4b and 8b submits MERGED 2026-12-27 (human /prm)**: autolens_profiling#590, PyAutoPulse#125. Next: the human's go for each RAL packet, then the rows and the Pulse designations.
- **Block-tridiagonal route MERGED 2027-01-02** (4-hour session of 2027-01-01): PyAutoArray#815, then autolens_profiling#609 (record `complete/2027/01/joint-colour-bands-chain-solver.md`). Since PyAutoArray#813 the positive-only solve no longer dominates. NumPy / numba only; the JAX route is unchanged. Cloud CPU, one thread, 1280 source pixels per band: 2 bands 1.37 to 0.86 s, 4 bands 7.3 to 2.1 s, 6 bands 17.6 to 3.7 s, 9 bands 8.2 s (before: a crash in NumPy's OpenBLAS for matrices above about 10000 rows, which #815 also avoids). Bands tied in another way than a chain, and systems which are too badly conditioned, keep the dense route.
