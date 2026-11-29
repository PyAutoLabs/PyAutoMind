Merged PyAutoBrain#775 on 2026-11-29 (human `/prm`). Slice M3b of the maintenance scope review (PyAutoBrain#769); issue PyAutoBrain#774. PyAutoHeart#382 (timing rows from `main` only) merged first.

The timing source counted Heart-flagged regressions only, so slow-but-stable tests, gates, scripts and imports never became findings. Now it reads Heart's absolute budgets (M3a `performance.over_budget`). Brain reads only Heart's flags (decision 4).

Now:
- **New keys,** all `judge` (decision 5), from Heart's stable row ids and full names, with Python legs folded:
  - `slow:unit:<repo>:<test file>`, one per file, top 10 tests in the evidence;
  - `slow:gate:<repo>:<workflow>`;
  - `slow:script:<repo>:<entry>`;
  - `timing:import:<repo>:<pkg>`, which also takes `slowed_imports` and red/yellow `import_time` regressions.
- **Orphan families:** red/yellow per-row `script_timing` / `workspace_testmode_timing` rows map to `timing:script:`. On the cloud board today only grey coverage rows exist.
- **One draft per target:** a regression on an over-budget target folds into its `slow:` finding. `fold_needles` makes an existing regression draft skip the `slow:` key. Failures (`smoke:`, `ci:`) never fold.
- **Honest closing (M8):** `read_carries` keeps `slow:` and `timing:import:` drafts of a budget-incomplete repo open, and every `slow:` draft on a pre-M3a board.
- **Release workflows:** release-execution workflows are never findings.
- **Action text:** speed is proven by CI on the PR head against Heart's baseline (`Before → after:`); laptop numbers are advisory; never raise a budget here.
- **Summaries** show Heart's leave threshold when a row is listed by hysteresis.

Evidence:
- **Tests:** 23 M3b tests, which fail on base `f801819` and on the pre-fix commit. Suite: 3067 passed, 3 skipped. CI 2/2 GREEN at `cd764a0`; merged as `3a56272`.
- **Live dry run,** twice: the same 37 new keys (27 `slow:unit`, 6 `slow:gate`, 1 `slow:script`, 3 `timing:import`).
- **Review:** an independent Opus review found FINDINGS. The three should-fixes were incomplete-repo imports, a fragile `Carried` set subclass, and two drafts per target. All were fixed in `cd764a0`; the re-review was CLEAN.

Still open:
- **Witness, live half:** a live maintenance shift opens at least one speed-up PR whose body carries before and after CI timings. The human launches it.
- **Residual nits:** a pre-M3a board after a Heart rollback does not carry over-budget-only import drafts. Whole-token matching treats spaces in workflow names as boundaries, which predates this slice.

## Original prompt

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
Issued: 2026-11-29
Epic: autonomous-orchestrators
Phase: 14
Consequence: judge
Witness: `batch maintain --dry-run` lists slow findings with stable keys; a live shift opens at least 1 speed-up PR whose body carries before and after CI timings
Review-minutes: 15
Lane: local-dev
Unattended: ready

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
