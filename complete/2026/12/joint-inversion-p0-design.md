## joint-inversion-p0-design
- issue: https://github.com/PyAutoLabs/PyAutoArray/issues/733
- completed: 2026-12-11
- epic: joint-inversion (phase 0)

- Design-only phase: no source edits, no branch, no PR. Deliverable is the design note at https://github.com/PyAutoLabs/PyAutoArray/issues/733#issuecomment-7626706949 (decisions D1–D13 with D7b and D11b, a locked API sketch, the test list behind the phase witnesses, eleven numpy checks of the matrix identities). Drafted by an Opus worker, reviewed in the Fable session.
- Signed off by the human in chat on 2026-12-11 ("all is good"), recorded at https://github.com/PyAutoLabs/PyAutoArray/issues/733#issuecomment-7626875439. Proposals P1–P5 accepted: relocate the mesh once against the reference border (also fixes today's `shared_preloads`, needs a release note); a 2×2 linear map on `DatasetModel`; R7's first clause holds only for positive-definite `H_b`; the factor-graph lead rule; phases 1b, 2a/2b/2c and a rectangular-mesh item.
- Decided by the human: the multi-wavelength mesh uses the reference band's adapt image; a combined adapt image is filed as `draft/feature/autoarray/joint_inversion_combined_adapt_image.md` (phase 8d).
- Findings: only the Delaunay family can be built onto a given mesh today (rectangular meshes ignore it, so `shared_preloads` does not share them); the PyAutoReduce frames manifest records no roll or Jacobian; the live `euclid_detailed` exposure plan (2026-12-08) was missed by the first survey and folded in as ledger findings E1–E7.
- Prompts filed as epic members: phase 1 (`joint_inversion_p1_joint_inversion.md`), 1b (`joint_inversion_p1b_dataset_model_linear_map.md`), 1c (`autoreduce/joint_inversion_manifest_jacobian_roll.md`), 2a, 2b, 2c, 7b (`joint_inversion_rectangular_mesh_defining_grid.md`), 8d.
- Still open: retiring the April placeholder `draft/feature/autoarray/multiwavelength_inversion.md` (the human's call).
- Gate: tests n/a (no code); smoke n/a; review: orchestrator read of the worker's note; Heart RED at the door, development override given by the human in chat for this design-only phase (https://github.com/PyAutoLabs/PyAutoArray/issues/733#issuecomment-7626034990); witness met. Closed on the human's command in chat ("Yes, close it").

## Original prompt

# Joint inversion phase 0 — design note: maths, API and alignment for joint multi-dataset inversions

Type: feature
Target: PyAutoArray
Repos:
- PyAutoArray
- PyAutoGalaxy
- PyAutoLens
- PyAutoReduce
Themes:
- multi-band
- pixelization
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: a design note posted on this phase's issue gives a decision with rationale for every question Q1–Q13 below, the human signs it off, and the phase 1 and phase 2 prompts are written into Mind with the locked decisions.
Review-minutes: 30
Unattended: ready
Lane: any
Epic: joint-inversion
Phase: 0
Filed: 2026-12-11
Issued: 2026-12-11

Phase 0 of the `joint-inversion` epic
(`draft/feature/autoarray/joint_inversion_epic.md`). **Design only: no source,
workspace or test edits.** The deliverable is a design note posted as a
comment on this phase's issue, in the style of the PyAutoLens#599 note
(options weighed, one decision and its rationale per question, a locked API
sketch), followed by the phase 1 and phase 2 prompts.

Read the epic ledger first, then
`Science/active/euclid_detailed/wiki/project/2026-12-08-exposure-level-modelling-plan.md`
and `Science/scratch/exposure_joint_inversion/test_shared.py` (the ledger's
findings E1–E7 summarise them; that project's phase 2 is this epic's phases
1–2 and its exposures are the first real data). Read only; nothing in the
science project is edited.

The ledger's rules R1–R9 were approved by the human on
2026-12-11 and are not reopened here; this phase works out the detail under
them. Read @PyAutoArray `autoarray/inversion/`, `autoarray/preloads/`,
`autoarray/dataset/dataset_model.py` and `autoarray/fit/fit_dataset.py`,
@PyAutoLens `autolens/lens/to_inversion.py` and
`autolens/imaging/model/analysis.py`, and @PyAutoGalaxy
`autogalaxy/galaxy/to_inversion.py`. Follow the lensing plan gate
(`lens/autolens_assistant/AGENTS.md`, then only the relevant `skills/` and
`wiki/core/` pages) before locking the source-reconstruction design.

## Questions to resolve

**Q1 — The joint inversion class.** Name and module. How the linking is
declared: which linear objects across datasets share parameters (summed) and
which are coupled. How per-dataset inversions are built and handed in (R1),
and how the joint object exposes `reconstruction`, the per-dataset mapped
reconstructed data, `regularization_term` and both log-determinant terms so
`fit_util.log_evidence_from` still assembles the evidence.

**Q2 — Linear light profiles.** In the summed case lens-light and source
intensities at one wavelength are shared across exposures as well as mapper
pixels. Confirm the linking covers every linear object, and say what happens
when exposures have different linear-object lists.

**Q3 — Joint Fit, Analysis and Result (R3).** Class names in PyAutoGalaxy and
PyAutoLens. The shape of the `Collection` of per-dataset models and how
shared priors are declared. Where per-dataset parameters live (`DatasetModel`,
regularization coefficient, lens light). How the Analysis enforces one mass
model (R5.2). What `Result` returns per dataset and for the joint source. How
it sits as one factor in a `FactorGraphModel`, and how it exports its mesh
through `shared_state_from` to imaging-plus-interferometer factors (R4b).

**Q4 — Colour regularizer form.** Decide between a scaled difference with one
free flux scale per band (recommended in the ledger) and SED templates. Give
the matrix: where the scale enters, that `H` stays positive-definite, and how
the regularization interface changes now that a regularization must see more
than one linear object. Per-band regularization coefficients alongside the
coupling coefficient.

**Q5 — Solve planner (R6).** How connected groups are found from the model.
The three first routes (summed, independent, dense coupled) and the interface
that lets a block-tridiagonal route be added later. Batched independent solves
when block sizes differ between bands. The static-structure rule under JAX:
show that the route is chosen before the jitted region. State the general
log-determinant of a non-block-diagonal `H`.

**Q6 — Positive-only solver.** How each route calls the positive-only solver,
and a measurement plan for its cost on a coupled system (sizes: 2, 4 and 9
bands at about 1250 source pixels).

**Q7 — Mesh reference frame (R5).** Which dataset is the reference and how the
user states it. Which adapt image builds the mesh in the multi-wavelength case
(reference band only, or a combination). Confirm every mesh type covered
(Delaunay, rectangular, adaptive rectangular) is a function of the lens model
and the reference dataset only, including source-plane extent and border
relocation. Mask footprint across datasets.

**Q7b — Border relocation (E2).** Decide between relocating the mesh once
against the reference dataset's border and not relocating it, and say how each
dataset's data grid relocates.

**Q8 — Registration inputs and conventions.** E3 has measured that a rigid
offset plus rotation is not enough for native Euclid VIS pixels: design the
per-dataset linear map (2×2 plus offset) on `DatasetModel`, how it composes
with the existing offset and rotation, how it is fixed from a WCS or left
free, and which phase it lands in. Use the E5 selftest as the model for the
R5.6 witness. Check whether the PyAutoReduce
frame manifest records each frame's roll relative to the reference or only
`target_pixel`; if it does not, write a small PyAutoReduce prompt. Check
whether a rigid offset plus roll is accurate enough across a cutout. Pin the
`DatasetModel` sign, order and rotation-centre conventions against a WCS, and
specify the R5.6 witness and the simulator support it needs.

**Q9 — Regularization and adapt images in the summed case.** With one `H` for
N exposures, which adapt image and which regularization instance define it
(#599 excluded `H` from sharing because adaptive regularization is
data-dependent).

**Q10 — Compatibility.** Each dataset keeps its own PSF, noise map,
over-sampling and sparse operator. Confirm R1 holds on the mapping, sparse and
numba paths, and name anything that hard-assumes one dataset downstream of the
inversion (plotters, aggregator, `Result`, adapt-image handling between SLaM
stages).

**Q11 — Visualization and Eyes (R8).** The figure list for the same-wavelength
and multi-wavelength likelihoods, the visualizer's output layout, the
`autolens_visualization` folders and `viz_manifest.yaml` entries, and where
the Eyes review gate sits in phases 4 and 8.

**Q11b — Compatibility with per-dataset convolution and masks (E6, E7).** Each
dataset keeps its own convolution scheme and its own mask pixel count; say how
the joint Analysis loops over datasets under JAX and what that does to compile
time for 2 to 8 exposures.

**Q12 — Lifecycle vocabulary.** Likelihood family and model names for the
profiling registry, the reference instrument, the mesh types and setups
covered first, and the Pulse and Insight entries each new likelihood needs.

**Q13 — Flux scale in the summed case (E4).** Shared amplitudes need every
exposure on one zero point. Decide whether that is a loader responsibility
only, or whether the joint Analysis also carries a per-dataset flux scale
(fixed or free), and how that relates to the per-band flux scale of Q4.

## Deliverable

1. The design note as a comment on this phase's issue: decisions D1–D12 with
   rationale, the locked API sketch, the test list behind each phase witness.
2. The phase 1 prompt (PyAutoArray) and phase 2 prompt (PyAutoGalaxy,
   PyAutoLens, autolens_workspace_test) written into Mind as epic members,
   carrying the locked decisions.
3. Any follow-up prompt the questions turn up (for example PyAutoReduce roll
   in the manifest).
4. A `Log` entry in the epic ledger.

Questions the worker cannot settle from the code or the ledger are parked for
the human, not guessed.
