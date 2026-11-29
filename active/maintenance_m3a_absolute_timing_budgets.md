# Maintenance M3a: Heart flags rows over an absolute timing budget

Type: feature
Target: pyautoheart
Repos:
- PyAutoHeart
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-11-29
Issued: 2026-11-29
Epic: autonomous-orchestrators
Phase: 14
Consequence: judge
Witness: the Heart board lists over-budget rows; two reads a day apart give the same set; an exempted row is absent
Review-minutes: 15
Lane: local-dev
Unattended: ready

Slice M3a of the maintenance scope review (phase 14). The plan is `Science/scratch/maintenance_scope_review_2026-11-29/PLAN.md`, approved by the human 2026-11-29 and copied into PyAutoBrain#769. Read its "short answer" (reason 3), sections 1 (row 5), 5 and 7. It can be built in parallel with M1; M3b and M7 wait on it.

## What

Heart flags timing rows that are over an absolute budget, not only rows that regressed against a baseline. Heart owns the budgets. Brain never reads the raw ranking; it reads Heart's `over_budget` rows (M3b).

## Why

- Heart flags a regression against a baseline only: unit tests at ≥2× and ≥2 s, gates at ≥1.5× and ≥120 s. It never flags "slow".
- The timing source counts Heart-flagged regressions only (`_maintain.py:145,573,676`), so every slow-but-stable test and gate is invisible.
- On 2026-11-29, 64 unit tests took over 5 s (the slowest 32.6 s) and none was a finding. One script was over 60 s.
- Keys are rebuilt from truncated text (`_maintain.py:749-765`, lines ending "…"). Heart should publish a stable id per row.

## Build

- Budgets in `config/repos.yaml` for unit tests, scripts, gates and imports.
  - Unit tests 5 s and scripts 60 s are approved starting values.
  - For gates and imports, propose values from the live distribution in the PR body for the human to pick at `/prm`.
- An `over_budget` state, with hysteresis so the set does not churn (for example: enter over the budget, leave only under a lower bound or after several green reads).
- Exemptions with a recorded reason. An exempted row is not flagged.
- Release-execution workflows stay human-only and are never flagged, even when over budget (Nightly Release, 104 minutes).
- A stable id per published timing row.

## Witness

The Heart board lists over-budget rows. Two reads a day apart give the same set. An exempted row is absent.

## Not in this slice

- Brain reading the rows and filing findings: M3b.
- Re-measuring parked census scripts: M2.
- CLI noise capture: M7.

## Human decisions that apply (all approved 2026-11-29)

4. Heart owns absolute timing budgets. Start with unit tests at 5 s and scripts at 60 s; this slice proposes gate and import values for the human to pick.
