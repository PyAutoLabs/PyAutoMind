Phase 0 of the `data-reduction` epic (PyAutoMind#635), closed 2026-12-12.

- Finding mapping completed in `draft/feature/autoreduce/data_reduction_epic.md`: B1-B5, F1-F6,
  L1-L3, B's guidance bullets and A1-A13 each have a route (phase, merged issue or prompt).
- Six prompts filed through intake: B5 `draft/bug/autoreduce/pyautoreduce_final_scale_source_is_recorded_only.md`,
  F6 `draft/feature/autoreduce/pyautoreduce_run_the_detector_angle_weight_test.md`,
  A6 `draft/feature/autoreduce/pyautoreduce_optional_output_grid_centre_final_r.md`,
  A9 `draft/feature/autoreduce/pyautoreduce_compare_a_reduction_against_a_refer.md`,
  A10 `draft/feature/autolens_workspace/autolens_workspace_data_preparation_residual_dia.md`,
  L1-L3 `draft/feature/autoarray/joint_inversion_requirements_from_wfc3_ir_f160w.md`
  (joint-inversion phase 9, the human's placement).
- A's `wiki/project/handoff_pyautoreduce.md` written (A1-A13, STAR / LENS tags); A's `state.md`
  bug list refreshed against `complete/2026/12/`.
- Cortex: ledger runs fixed (18016bc: F814W wave 2 runs closed, 421147 / 422307 running; F160W GPU
  aliasing arrays 421632 / 421694 / 421935 / 422308 recorded); PyAutoCortex#115 (F814W `local_path`
  to `complete/`, F160W `partition: both`, dashboard regenerated).
- Witness: mapping holds. `cortex drift` clean for `reduce_hst_f160w`; `reduce_hst_f814w` keeps
  `category_status` and a `ral_category` warning because the human kept the row `active`
  (2026-12-12) until 421147 and 422307 finish. Retiring it is the human's step.
- Not routed on purpose: A's "Deferred until after the formalisation" list (exposure-level F814W
  is D3), retiring either project. No Cortex `result` / `lesson` entries; D1-D4 untouched.

## Original prompt

# Data reduction phase 0: close the loop on the two finished HST reduction projects

Type: maintenance
Target: PyAutoMind
Repos:
- PyAutoMind
- PyAutoCortex
Themes:
- reduce
- mind-workflow
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: every row of B's handoff tables and every numbered item of A's wrap-up has a Mind prompt path, an issue, or a phase of the data-reduction epic against it in the epic ledger; the `cortex` drift check is clean for both projects.
Review-minutes: 10
Unattended: ready
Lane: wsl-data
Epic: data-reduction
Phase: 0
Filed: 2026-12-12
Issued: 2026-12-12

Phase 0 of the `data-reduction` epic (ledger:
`draft/feature/autoreduce/data_reduction_epic.md`). The epic formalises data
reduction around PyAutoReduce so that what science projects learn is
retained in the library, the workspace and an assistant.

## Why

Two reduction projects have run on the same three SLACS lenses (0946, 1430,
0252):

- A = `Science/complete/reduce_hst_f814w` (ACS F814W).
- B = `Science/development/reduce_hst_f160w` (WFC3/IR F160W).

Their findings are only partly filed. B's
`wiki/project/handoff_pyautoreduce.md` is the only handoff file; A has none
(its lessons are in a wrap-up journal). Unfiled from B: B3 (TweakReg trigger
not wired; draft exists), B4 (IR driz_cr clips star cores; draft exists), L1
(exposure-level modelling requirements; draft exists), F2-F6 (not drafted),
B5 (minor). From A's wrap-up: STDPBF route, grid-centre option, QA checks:
proposals with no filing. A's `wiki/project/state.md` is stale (it lists
merged bugs as not started). The Cortex rows are out of date: both projects
are registered on origin/main (`projects.yaml:576-599`), both
`status: active`, both `assistant: autolens_assistant`, both `local_path`
under `development/`, but the F814W folder is in `complete/` and its ledger
still lists wave 2 runs as open.

## Scope

- File through intake every unfiled finding from B's
  `wiki/project/handoff_pyautoreduce.md` and `wiki/project/drafts/`: B5, F2 library PSF route, F3
  exposure-level product, F4 per-exposure sky, F5 star aliasing test, F6
  detector-angle weight test for IR, and L1 exposure-level modelling
  requirements (to be filed with Euclid phase 2, as the handoff says). Also
  from A's wrap-up journal: the STDPBF route, the grid-centre option and the
  QA checks.
- Where a finding is covered by a later phase of this epic (F2, F3, F4 ->
  phase 6; F5 -> phase 4), do not file a duplicate: record the mapping in
  the epic ledger ("Finding mapping for phase 0") instead. B3 (TweakReg
  trigger not wired) and B4 (IR driz_cr clips star cores) map to phase 6e,
  which owns the fix for both: file no duplicate prompt for either; the
  ledger already records the mapping.
- `result` and `lesson` Cortex ledger entries are written only in the
  human's words (Cortex `REFERENCE.md:32,60-63`), so findings go in as Mind
  prompts, not as Cortex results.
- Write the missing handoff file for A in the shape of B's, with each item
  tagged STAR or LENS evidence.
- Fix the Cortex rows: the F814W `local_path` (the folder is in
  `complete/`), its status, and its ledger's open wave 2 runs
  (421143-421149, 421631); record B's GPU aliasing arrays, which are in the
  journal only. Use the cortex verbs; ask the human before `retire`.
- Refresh A's stale `wiki/project/state.md` bug list against Mind's
  `complete/2026/12/`.

## Out of scope

- Any code change in PyAutoReduce or the workspaces.
- Writing Cortex `result` or `lesson` entries in anything other than the
  human's words.
- Retiring a Cortex project without the human's go.

## Dependencies

None inside the epic; phases 0, 1, 1b, 2, 3 and 4 are independent. Phase 3's
witness (a dry run of the research ladder on `reduce_hst_f160w` with no
unrouted rows) reads cleanly only once this phase is done. Rulings D1-D3 do
not affect it.

## Evidence

- B: `Science/development/reduce_hst_f160w/wiki/project/handoff_pyautoreduce.md`,
  `wiki/project/drafts/`, its journal (GPU aliasing arrays).
- A: `Science/complete/reduce_hst_f814w` wrap-up journal and
  `wiki/project/state.md`.
- Cortex `projects.yaml:576-599`; Cortex `REFERENCE.md:32,60-63`.
- Mind `complete/2026/12/` for the merged bugs.
