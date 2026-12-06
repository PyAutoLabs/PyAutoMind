# Shift reliability 4: brief drafts expected-effects; worktree_remove gets a regenerable-data allowlist

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
Themes:
- mind-workflow
Difficulty: medium
Autonomy: safe
Priority: normal
Status: draft
Consequence: judge
Witness: `pytest tests/` in PyAutoBrain with new cases — `batch brief --new` writes a drafted `expected-effects:` line, marked as a draft for human confirmation, for each planned member that merges into a library and none for workspace-only members; `worktree_remove` on a fixture worktree deletes untracked files matching the allowlist (simulated datasets, test-mode output) without asking and still stops on any other untracked data
Review-minutes: 10
Unattended: ready
Lane: local-dev
Filed: 2026-12-06
Epic: shift-reliability
Phase: 4
Blocked-by: draft/feature/pyautobrain/shift_reliability_p3b_worker_ral_ssh.md (same batch-conductor files; ship 3b first)

Source: shift 2026-12-06-pm (PyAutoMind#619, record `batches/2026-12-06-pm.md`); epic ledger `draft/feature/pyautobrain/shift_reliability_epic.md` (incident numbers below are the ledger's). Filed 2026-12-06 with human approval ("file as epic and then do them in auto mode").

## Background

Incident 10: the 2026-12-06-pm session drafted `expected-effects:` lines by
hand. The rules say the human writes them, but nothing drafts them for the
human to confirm.

Incident 11: close-out workers decided by themselves that worktree data
(simulated datasets, test-mode output) was regenerable before deleting it.

## Task

1. `brief --new` (`_brief.py`) drafts `expected-effects:` for each planned
   member that merges into a library, from its prompt's Witness and target,
   clearly marked as a draft that the human confirms or edits; the human stays
   the writer of record.
2. `@PyAutoBrain/bin/worktree.sh` `worktree_remove` gets an explicit,
   documented regenerable-data allowlist (simulated datasets, test-mode
   output paths); untracked data on the list goes without asking, everything
   else still asks. Close-out templates point at the allowlist instead of
   letting the worker judge.
3. Tests as in the witness.
