# Phase 7a S1: Golden-number schema, generator and checker (autolens cases)

Type: test
Target: autolens_workspace_test
Repos:
- autolens_workspace_test
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-11-29
Epic: autonomous-orchestrators
Phase: 14
Consequence: judge
Witness: `golden/check.py` passes on main for numpy, JAX fp64 and numba; a control run that scales one term by 1+1e-8 fails the JAX row and the golden row
Review-minutes: 30
Lane: local-dev
Unattended: never
Depends-on: —

Slice S1 of phase 7a (golden-number invariance and numpy/JAX/numba parity gates). It runs inside phase 14, the maintenance orchestrator. The plan is `Science/scratch/phase_7a_plan_2026-11-29/plan.md` (approved 2026-11-29, PyAutoBrain#765); read its sections 2a–2f before starting.

## What

Build the golden layer: a JSON schema with provenance (library and stack versions, backend, dtype, CPU class, date, dataset sha256), a generator and a checker in `golden/`, about 12 autolens cases. Measure the per-backend floors and freeze tolerance table 2b of the plan.

## Open question

Open questions 2 (commit the small golden datasets, or keep only sha256 and regenerate?) and 3 (leave the existing `jax_likelihood` `rtol=1e-4` pins alone, or tighten them?). The plan's defaults are to keep only the sha256 plus a regenerate step, and to leave the 1e-4 pins alone. Confirm before building.
