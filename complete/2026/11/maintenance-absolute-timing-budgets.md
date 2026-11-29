Merged PyAutoHeart#379 on 2026-11-29 (human `/prm`). Slice M3a of the maintenance scope review (PyAutoBrain#769); issue PyAutoHeart#378. Gate and import budgets were left at the shipped values: `gate_s` 480 s, `import_s` 2.5 s.

Heart flagged a timing row only when it regressed against its own baseline, so a slow-but-stable test was never flagged. Now Heart has absolute budgets in `config/repos.yaml` `budgets:` (unit tests 5 s, scripts 60 s, gates 480 s, imports 2.5 s).

Now:
- A row over its budget is `over_budget`, with hysteresis: it enters above the budget and leaves only below 0.8 × budget.
- A row with no measurement today (outside the top-N cut, or its check's results missing) stays over budget for up to 3 reads, marked `carried`.
- Every exemption needs a reason; an exemption that matches no row today is published with `matched: false`.
- Release-execution workflows (Nightly Release, PyAuto Release, Release Integrate) are never flagged.
- Stable row ids: `unit:`, `import:`, `script:`, `gate:`.
- The board gains `performance.over_budget`, `budget_exempt`, `budget` and an "Over budget" panel.
- Advisory only: no `monitoring.findings` rows, and readiness is unchanged.

Evidence:
- **Tests:** suite 1585 passed; the new tests fail on base `234dd42`. CI 2/2 GREEN at `31757ed`.
- **Replay** of the committed `timings/` record, 11-27 → 11-28 → 11-29: unit 57/66/69, script 0/2/2, gate 5/5/5, import 6/6/6. No row leaves between days; every difference is a genuine entry.
- **Review:** an independent Opus review was CLEAN. Its two should-fixes (silent exemption ids; carry when a check's results are missing) and two nits were fixed.
- **Heart:** dev-ship GREEN.

Still open:
- **Witness, live half:** two daily `heart-health.yml` ticks after merge show the same over-budget set (bar genuine entries), with Nightly Release absent.
- **Follow-up before M3b:** timing rows come from each leg's newest artifact on any branch, release branches included. `select_artifacts`, `previous_unit_rows` and `previous_script_rows` have no branch filter.

Unblocks M3b (with M1) and M7.

## Original prompt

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
