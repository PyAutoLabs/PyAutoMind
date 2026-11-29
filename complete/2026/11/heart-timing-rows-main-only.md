Merged PyAutoHeart#382 on 2026-11-29 (human `/prm`). Issue PyAutoHeart#381. Filed from the M3a record (`complete/2026/11/maintenance-absolute-timing-budgets.md`, "Still open") and landed before M3b.

Heart's timing rows came from the newest artifact on any branch: PR legs, feature branches and `release/*`. The committed record held about 700 `main` lines plus dozens of non-main lines in each of `timings/unit` and `timings/scripts`. Those rows fed M3a's over-budget set, which M3b turns into Brain findings.

Now:
- **Selection.** `smoke_timings.select_artifacts`, shared with unit timings, takes the newest non-expired artifact per leg among `main` runs only. A fork PR from a branch named `main` (`head_repository_id` ≠ `repository_id`) is not `main`.
- **Baselines and history.** `previous_script_rows`, `previous_unit_rows` (windowed and legacy) and `import_history` skip non-`main` lines, as `unit_history` did. A line with no `head_branch` is skipped.
- **No silent fallback.** A leg with no `main` artifact in the listing window gives no row and a sidecar `notes` line. The note is carried into the `state/` rollups keyed by repo; it is not on the board and is not a monitoring finding.
- **The record stays append-only.** `timings/README.md` gains the doctrine.

Evidence:
- **Tests:** 11 new tests fail on base `b9d6e11`. Suite: 1596 passed. CI 2/2 GREEN at `82f76db`; merged as `15b0279`.
- **Replay** of `timings/` 11-27 → 11-29: the over-budget set goes 69 → 73, 75 → 79 and 81 → 90.
  - Every row that leaves got its over-budget state from a non-main leg.
  - The rows that join are `main` rows that release or PR legs had displaced.
- **Review:** an independent Opus review found FINDINGS. The should-fix was the fork `main` branch; it was fixed, and the re-review was CLEAN. The reviewer confirmed on a live listing that `workflow_run` carries both repository ids.

Still open:
- **Witness, live half:** the next daily `heart-health.yml` tick builds the over-budget set from `main` legs only.
- **Not measured:** the `per_page=100` listing window. If the "no main run" note appears, add a `?name=` filter per leg.

## Original prompt

# Heart timing rows come from the newest artifact on any branch

Type: bug
Target: pyautoheart
Repos:
- PyAutoHeart
Difficulty: small
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-11-29
Issued: 2026-11-29
Epic: autonomous-orchestrators
Phase: 14
Consequence: judge
Witness: a unit test where the newest `unit-timings-*` / `smoke-timings-*` artifact is from a PR or release branch and an older one is from `main`: `select_artifacts`, `previous_unit_rows` and `previous_script_rows` pick the `main` one; the test fails on base; replaying the committed `timings/` record gives the same over-budget set bar rows that came from non-main legs
Review-minutes: 10
Lane: local-dev
Unattended: ready

Follow-up named in the M3a record (`complete/2026/11/maintenance-absolute-timing-budgets.md`, PyAutoHeart#379, "Still open"). Build it **before M3b**: M3b makes Brain file Heart's `over_budget` rows, so those rows must describe `main`.

## What

Heart's timing rows (unit tests, smoke scripts, and so the M3a over-budget set) must come from `main` runs only. Today they come from the newest artifact on any branch: a PR leg, a feature branch or a release branch.

## Why

- `select_artifacts` in `heart/checks/smoke_timings.py:233` takes the newest non-expired artifact per name. It records `head_branch` (:282) but never filters on it. `heart/checks/unit_timings.py:235` wraps it.
- `previous_script_rows` (`heart/timings.py:582`) and `previous_unit_rows` (`heart/timings.py:742`) have no branch filter either.
- Only `unit_history` filters to `main` (`heart/timings.py:952`).
- Library `main.yml` callers run `lib-tests.yml` on `push` and `pull_request`, so a PR leg's artifact can be the one picked. Release branches upload under the same artifact names.

## Build

- Filter to the repo's default branch (`main`) in `select_artifacts` (both the smoke and unit callers) and in `previous_script_rows` / `previous_unit_rows`, the same way `unit_history` does.
- A repo with no `main` artifact in the listing window gives no row: an explicit "no main run in window" note, never a silent fallback to another branch.
- Tests: newest artifact non-main and an older main one → the main one wins; only non-main → no row, with the note. They fail on base.

## Not in this slice

- M3b (Brain reads `over_budget`) and any budget value.
- Workspace-validation release legs, which `release_exec` already keeps out of budgets.
