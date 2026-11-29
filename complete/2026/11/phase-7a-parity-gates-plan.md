Plan approved by the human on 2026-11-29 (PyAutoBrain#765; planning only, no code). This was Phase 14.6 of the maintenance orchestrator.

The plan is in `Science/scratch/phase_7a_plan_2026-11-29/plan.md`. Its main points:
- **Golden number:** one figure of merit and its terms, at a fixed instance on a small hashed dataset, for each compute setup. Goldens are JSON with provenance, kept in `golden/` in each `*_workspace_test` repo, and regenerated only by a `judge` PR.
- **Tolerances:**
  - numpy vs JAX fp64: rtol 1e-7;
  - numpy vs numba: 1e-10;
  - fp64 vs mixed precision: 1e-3, not yet measured;
  - golden vs current: 1e-12 for numpy and numba, 1e-9 for JAX.
- **Where the gate runs:** per PR in CI (about 10 min), nightly as a Heart `golden_parity` family that feeds maintenance shifts, and per release as a RAL array for GPU and mixed precision.
- **Earning `notify`:** a report on the PR's head commit, coverage of every changed file, and no edits to goldens or tolerances.

Corrections to the 2026-11-27 survey:
- 22 autolens `jax_likelihood` scripts pin a literal value, and all 72 assert numpy vs JAX.
- 146 profiling `parity.json` witnesses already compare numba and JAX against numpy, but nothing reads them.
- `export/parity.py` compares results tables, not backends.

Build slices filed as drafts:
- S1: `draft/test/autolens_workspace_test/golden_parity_s1_schema_generator_checker.md`
- S2: `draft/test/autogalaxy_workspace_test/golden_parity_s2_autogalaxy_autofit_cases.md`
- S3–S5: `draft/feature/pyautoheart/golden_parity_s{3,4,5}_*.md`
- S6–S7: `draft/feature/pyautobrain/golden_parity_s{6,7}_*.md`
- S8: `draft/research/autolens_profiling/golden_parity_s8_tier_c_mixed_gpu_ral.md`

Still open: the plan's six open questions. Q1, Q4 and Q5 sit on S3, S6 and S7, which are marked `Unattended: needs-decision` or `never`. Q2 and Q3 sit on S1. Q6 (does "no JAX in unit tests" still hold?) is assumed to be yes.

## Original prompt

# Phase 7a plan: golden-number invariance and numpy/JAX/numba parity gates (planning only)

Type: research
Target: PyAutoBrain
Repos:
- PyAutoBrain
- PyAutoHeart
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-11-27
Epic: autonomous-orchestrators
Phase: 14
Consequence: judge
Witness: a written plan, approved by the human, that inventories the existing golden and parity scripts and tests, proposes one Heart check and its run cadence, and states the `notify` rule an invariance-guarded refactor would earn
Review-minutes: 15
Lane: any
Unattended: never
Issued: 2026-11-29
Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/765

Slice 14.6 of `draft/feature/pyautobrain/maintenance_orchestrator.md`: phase 7a runs inside phase 14. No build.

## What the 2026-11-27 survey found

Nothing exists as a gate. There are scattered pieces:
- PyAutoFit `test_autofit/non_linear/samples/golden/`;
- `autofit/export/parity.py`;
- the `scripts/misc/jax_assertions/*parity*.py` workspace-test scripts;
- `imaging/simulator/use_jax_parity.py`;
- `graphical/ep_parity.py`;
- two `autolens_workspace_test` likelihood-value scripts.

There is no numpy/JAX/numba three-way parity anywhere.

## The plan must settle

- **What counts as a golden number**, and where the goldens live.
- **Tolerance policy per backend**, including fp64 vs mixed precision.
- **Where the gate runs:** a Heart check, CI or nightly, at what cost.
- **What earns `notify`:** how a refactor's PR proves it left every golden number unchanged, which makes it `notify`-tier work.
