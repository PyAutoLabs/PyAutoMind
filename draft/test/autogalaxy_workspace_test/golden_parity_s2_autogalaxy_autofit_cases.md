# Phase 7a S2: Golden cases for autogalaxy and autofit

Type: test
Target: autogalaxy_workspace_test
Repos:
- autogalaxy_workspace_test
- autofit_workspace_test
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-11-29
Epic: autonomous-orchestrators
Phase: 14
Consequence: glance
Witness: the check passes on main in both repos; the same 1+1e-8 control fails
Review-minutes: 15
Lane: local-dev
Unattended: ready
Depends-on: S1 (`draft/test/autolens_workspace_test/golden_parity_s1_schema_generator_checker.md`)

Slice S2 of phase 7a (golden-number invariance and numpy/JAX/numba parity gates). It runs inside phase 14, the maintenance orchestrator. The plan is `Science/scratch/phase_7a_plan_2026-11-29/plan.md` (approved 2026-11-29, PyAutoBrain#765); read its sections 2a–2f before starting.

## What

Add golden cases to autogalaxy_workspace_test and autofit_workspace_test using the S1 schema, generator and checker.
