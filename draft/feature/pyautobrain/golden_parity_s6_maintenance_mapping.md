# Phase 7a S6: Maintenance mapping for `golden_parity` findings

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
Consequence: glance
Witness: `batch maintain --dry-run` on a fixture board lists one stably keyed finding per fail, with the right tier
Review-minutes: 15
Lane: local-dev
Unattended: needs-decision
Depends-on: S4

Slice S6 of phase 7a (golden-number invariance and numpy/JAX/numba parity gates). It runs inside phase 14, the maintenance orchestrator. The plan is `Science/scratch/phase_7a_plan_2026-11-29/plan.md` (approved 2026-11-29, PyAutoBrain#765); read its sections 2a–2f before starting.

## What

Map `golden_parity` findings to maintenance drafts: a summary, a tier and a bisect recipe in the draft. A `not_assessed` or stale finding becomes a `glance` maintenance draft; a real fail is `judge`.

## Open question

Open question 4: may a maintenance shift open a golden regeneration PR (the human merges), or only file the finding? The plan's default is to file the finding only.
