# Phase 7a S4: Heart `golden_parity` check family and collector

Type: feature
Target: pyautoheart
Repos:
- PyAutoHeart
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-11-29
Epic: autonomous-orchestrators
Phase: 14
Consequence: glance
Witness: a `heart` tick on a fixture artifact with one `fail` shows a red monitoring row and a yellow readiness reason
Review-minutes: 15
Lane: local-dev
Unattended: ready
Depends-on: S3

Slice S4 of phase 7a (golden-number invariance and numpy/JAX/numba parity gates). It runs inside phase 14, the maintenance orchestrator. The plan is `Science/scratch/phase_7a_plan_2026-11-29/plan.md` (approved 2026-11-29, PyAutoBrain#765); read its sections 2a–2f before starting.

## What

Add a Heart `golden_parity` family: a collector, a readiness weight and a board row. Failures flow to maintenance shifts through the existing monitoring adapter.
