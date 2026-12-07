## shift-reliability-p3a-navigator
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/807
- completed: 2026-12-07
- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/808
- epic: shift-reliability (phase 3a)
- merge: human-typed /prm, merge commit c92292202a33046b45ca6d58952af200ef5b4dee; CI GREEN

Summary:
- New `pyauto-brain navigator-regen` (`bin/navigator_regen.py`: check / refresh / merge-main / pr-update) regenerates a workspace's `llms-full.txt` + `workspace_index.json` via PyAutoHands `regenerate_navigator.py` and runs the CI staleness check locally; refuses a dirty tree.
- Shift workers (`worker_template.md`) and `ship_workspace` run `navigator-regen refresh` before PR-open; the branch-update session runs `navigator-regen pr-update` after a sibling merge, resolving conflicts only when they touch the two generated files.
- Watcher updates a workspace PR for same-repo sibling merges and runs one close-out per workspace repo at a time; merge only on GREEN CI on the regenerated head (`--match-head-commit`).
- `AUTONOMY.md` ruling (a) and batch `AGENTS.md` amended to allow the one mechanical regeneration push. The human approved this governance extension in chat on 2026-12-07 ("Approve, then /prm"); recorded as R5 in the epic ledger.
- Gates at PR-open: tests 3381 passed, smoke n/a (organ change), review CLEAN after fixes (259d157), Heart dev GREEN, witness PASS (local only). No PyAutoHands change needed.
- Unblocks phase 4a (`draft/feature/pyautobrain/shift_reliability_p4a_drafted_expected_effects.md`).

## Original prompt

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
Status: active
Consequence: judge
Witness: local only, opening no real workspace PR — in a temporary autolens_workspace checkout with a newly added script, the ship_workspace / shift-worker pre-PR gate runs `python PyAutoHands/autohands/regenerate_navigator.py autolens`, after which `git diff --exit-code -- llms-full.txt workspace_index.json` on a second regeneration is clean (the local staleness check), and before regeneration it is not; a Brain test shows the close-out/branch-update path, after a sibling merge, rewrites only `llms-full.txt` and `workspace_index.json`, commits them, and waits for green CI on the new head before the merge step
Review-minutes: 10
Unattended: ready
Lane: local-dev
Filed: 2026-12-06
Issued: 2026-12-06
Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/807
Epic: shift-reliability
Phase: 3a
Unblocked 2026-12-06: its gate, phase 2, MERGED as PyAutoBrain#806 (record `complete/2026/12/shift-reliability-p2-watcher-origin.md`).

Source: shift 2026-12-06-pm (PyAutoMind#619, record `batches/2026-12-06-pm.md`); epic ledger `draft/feature/pyautobrain/shift_reliability_epic.md` (incident numbers below are the ledger's). Filed 2026-12-06 with human approval ("file as epic and then do them in auto mode"); revised 2026-12-06 after adversarial review and the human's rulings R1–R4 (recorded in the ledger). Runs via `--auto` `/start_dev` from a chat session, not via a shift: PyAutoBrain is an organ a shift never edits (`self_organ_why`).

## Background

Incident 7: shift PRs autolens_workspace#729 and #730 failed CI
`navigator / Catalogue staleness`. Workers added scripts without rerunning
PyAutoHands `autohands/regenerate_navigator.py autolens` (it regenerates
`llms-full.txt` + `workspace_index.json`), and sibling PRs then collided on
those generated files.

## Task

1. `skills/ship_workspace` and the shift worker's pre-PR gate
   (`agents/conductors/batch/worker_template.md` and its checks) run
   `regenerate_navigator.py <workspace>` and the local staleness check
   (regenerate, then `git diff --exit-code` on the two files), for any
   workspace that has the navigator workflow.
2. The close-out / branch-update path (`closeout_update_template.md` and
   code) regenerates those two files after a sibling merge and commits them.
   Mechanical, those two files only; any other conflict still stops for a human.
3. Requirement: the regeneration commit must get green CI on its new head
   before the close-out merges. A green run on the old head does not count.
4. If the generator itself needs a change (e.g. a `--check` mode), file a
   PyAutoHands prompt at plan time under this epic rather than editing Hands here.
5. Do not open a real workspace PR to prove the witness.
