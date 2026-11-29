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
