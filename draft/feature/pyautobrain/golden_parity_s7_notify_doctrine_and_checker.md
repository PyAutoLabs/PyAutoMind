# Phase 7a S7: `notify` doctrine for invariance-guarded refactors, plus a PR-evidence checker

Type: feature
Target: pyautobrain
Repos:
- PyAutoBrain
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-11-29
Epic: autonomous-orchestrators
Phase: 14
Consequence: judge
Witness: the checker passes a fixture PR that meets plan section 2d and refuses one for each disqualifier
Review-minutes: 25
Lane: local-dev
Unattended: never
Depends-on: S3

Slice S7 of phase 7a (golden-number invariance and numpy/JAX/numba parity gates). It runs inside phase 14, the maintenance orchestrator. The plan is `Science/scratch/phase_7a_plan_2026-11-29/plan.md` (approved 2026-11-29, PyAutoBrain#765); read its sections 2a–2f before starting.

## What

Edit `AUTONOMY.md` so an invariance-guarded refactor earns `notify` (plan section 2d). Add a PR-evidence checker in `review`. A refactor PR must show three things: a golden report computed on its own head commit, a covers-map that intersects every changed file, and no edits to golden files or tolerances.

## Open question

Open question 5: is `glance` the right ceiling for refactors of mixed-precision or GPU-only paths until Tier C runs per PR? The plan's default is yes.
