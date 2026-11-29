# Phase 7a S3: Tier A: run the golden check in CI and publish its report

Type: feature
Target: pyautoheart
Repos:
- PyAutoHeart
- autolens_workspace_test
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-11-29
Epic: autonomous-orchestrators
Phase: 14
Consequence: glance
Witness: a pinned run on a library branch with an injected 1e-8 change goes red; on main it is green
Review-minutes: 15
Lane: local-dev
Unattended: needs-decision
Depends-on: S1

Slice S3 of phase 7a (golden-number invariance and numpy/JAX/numba parity gates). It runs inside phase 14, the maintenance orchestrator. The plan is `Science/scratch/phase_7a_plan_2026-11-29/plan.md` (approved 2026-11-29, PyAutoBrain#765); read its sections 2a–2f before starting.

## What

Run the golden check in `smoke_tests.yml` and `workspace-smoke-pinned.yml` (about 10 min per PR) and publish `golden_report.{json,md}`.

## Open question

Open question 1: should Tier A block PR CI, or only feed `notify` evidence at first? The plan proposes advisory until 20 clean nightly runs, then blocking.
