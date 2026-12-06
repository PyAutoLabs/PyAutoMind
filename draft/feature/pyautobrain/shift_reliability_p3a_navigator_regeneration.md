# Shift reliability 3a: workers regenerate the workspace navigator before a PR and after a sibling merge

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
Themes:
- ci-smoke
- mind-workflow
Difficulty: medium
Autonomy: safe
Priority: high
Status: draft
Consequence: judge
Witness: on an autolens_workspace worktree with a newly added script, the ship_workspace / shift-worker pre-PR gate runs `python PyAutoHands/autohands/regenerate_navigator.py autolens` and the local catalogue staleness check, and the resulting PR passes CI `navigator / Catalogue staleness` first time; a Brain test shows the close-out/branch-update path, after a sibling merge, rewrites only `llms-full.txt` and `workspace_index.json` and commits them
Review-minutes: 10
Unattended: ready
Lane: local-dev
Filed: 2026-12-06
Epic: shift-reliability
Phase: 3a
Blocked-by: draft/feature/pyautobrain/shift_reliability_p2_watcher_reads_origin_main.md (same batch-conductor files; ship 2 first)

Source: shift 2026-12-06-pm (PyAutoMind#619, record `batches/2026-12-06-pm.md`); epic ledger `draft/feature/pyautobrain/shift_reliability_epic.md` (incident numbers below are the ledger's). Filed 2026-12-06 with human approval ("file as epic and then do them in auto mode").

## Background

Incident 7: shift PRs autolens_workspace#729 and #730 failed CI
`navigator / Catalogue staleness`. Workers added scripts without rerunning
PyAutoHands `autohands/regenerate_navigator.py autolens` (it regenerates
`llms-full.txt` + `workspace_index.json`), and sibling PRs then collided on
those generated files.

## Task

1. `skills/ship_workspace` and the shift worker's pre-PR gate
   (`agents/conductors/batch/worker_template.md` and its checks) run
   `regenerate_navigator.py <workspace>` and the same staleness check CI runs,
   locally, for any workspace that has the navigator workflow.
2. The close-out / branch-update path (`closeout_update_template.md` and
   code) regenerates those two files after a sibling merge and commits them.
   Mechanical, those two files only; any other conflict still stops for a human.
3. If the generator itself needs a change (e.g. a `--check` mode), file a
   PyAutoHands prompt at plan time under this epic rather than editing Hands here.
