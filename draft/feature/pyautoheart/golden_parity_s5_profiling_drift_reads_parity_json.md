# Phase 7a S5: `profiling_drift` reads profiling `parity.json` witnesses

Type: feature
Target: pyautoheart
Repos:
- PyAutoHeart
Difficulty: small
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-11-29
Epic: autonomous-orchestrators
Phase: 14
Consequence: glance
Witness: a fixture witness with `status: diverged` appears as a finding; the 146 live witnesses give 0
Review-minutes: 10
Lane: local-dev
Unattended: ready
Depends-on: —

Slice S5 of phase 7a (golden-number invariance and numpy/JAX/numba parity gates). It runs inside phase 14, the maintenance orchestrator. The plan is `Science/scratch/phase_7a_plan_2026-11-29/plan.md` (approved 2026-11-29, PyAutoBrain#765); read its sections 2a–2f before starting.

## What

Heart's `profiling_drift` check scans `pinned_drift` but not the `autolens_profiling` `results/**/parity.json` witnesses (numpy vs JAX and numba, all `match` today). Read them and report `diverged` and `not_assessed`.
