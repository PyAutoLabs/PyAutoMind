# Maintenance M3b: slow and orphan timing rows become findings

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
Witness: `batch maintain --dry-run` lists slow findings with stable keys; a live shift opens at least 1 speed-up PR whose body carries before and after CI timings
Review-minutes: 15
Lane: local-dev
Unattended: ready
Blocked-by: draft/feature/pyautobrain/maintenance_m1_judge_tasks_may_start.md, draft/feature/pyautoheart/maintenance_m3a_absolute_timing_budgets.md (M1 and M3a first)

Slice M3b of the maintenance scope review (phase 14). The plan is `Science/scratch/maintenance_scope_review_2026-11-29/PLAN.md`, approved by the human 2026-11-29 and copied into PyAutoBrain#769. Read its "short answer" (reason 3), sections 1 (rows 3b and 5), 2, 3 and 7. Build after M1 and M3a.

## What

The timing source reads Heart's `over_budget` rows, slowed imports and the three orphan timing families, and files them as findings. After this, a shift takes slow tests and gates.

## Why

- The timing source counts Heart-flagged regressions only (`_maintain.py:145,573,676`).
- `script_timing`, `import_time` and `workspace_testmode_timing` monitoring rows are excluded by the monitoring adapter and read by no other adapter (`_maintain.py:82-86`).
- The timing source also skips imports (`_maintain.py:590-607`), though Heart publishes `slowed_imports`.

## Build

- Read `over_budget` rows from Heart (M3a). Brain never reads the raw ranking.
- Keys:
  - `slow:unit:<repo>:<test file>`, grouped per test file;
  - `slow:gate:<repo>:<workflow>`;
  - `slow:script:<repo>:<entry>`;
  - `timing:import:<repo>:<pkg>`.
- Read `script_timing`, `import_time` and `workspace_testmode_timing`.
- Use Heart's stable row id where it exists, not keys rebuilt from truncated text.
- Tier floor `judge` for every new key.
- Action text in the generated prompt: the proof of a speed-up is the CI duration on the PR head against Heart's baseline, never laptop wall-clock. On 2026-11-28 scripts hit 300 s timeouts at load 33–36 on 12 cores (#707). Laptop numbers are advisory.
- A gate speed-up edits a workflow file and is `judge` always (11-27 decision 2). Release-execution workflows are never findings.

## Witness

`batch maintain --dry-run` lists slow findings with stable keys. A live maintenance shift opens at least one speed-up PR whose body carries before and after CI timings.

## Not in this slice

- Setting or changing budgets: Heart, M3a.
- `glance` for test speed-ups: not yet (decision 7).
- Library code speed-ups that earn `notify` through phase 7a.

## Human decisions that apply (all approved 2026-11-29)

4. Heart owns absolute timing budgets; Brain reads only Heart's flags.
5. Tier floors: over-budget timing and imports are `judge`.
7. No `glance` for test speed-ups yet. Revisit after 5 `judge` speed PRs merge clean.
