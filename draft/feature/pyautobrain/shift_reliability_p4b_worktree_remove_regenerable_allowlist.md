# Shift reliability 4b: worktree_remove gets a human-ruled regenerable-data allowlist

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
Themes:
- mind-workflow
Difficulty: small
Autonomy: human-required
Priority: normal
Status: draft
Consequence: judge
Gate: the human rules which paths count as regenerable (simulated datasets, test-mode output, others) before any dev starts
Gate-cleared: 2026-12-07 — R9 (epic ledger)
Witness: `pytest tests/` in PyAutoBrain with new cases — on a fixture worktree, `worktree_remove` removes untracked or ignored files matching the ruled allowlist, and refuses (naming the paths) when any untracked or ignored file outside the allowlist would be deleted; close-out templates cite the allowlist instead of asking the worker to judge
Review-minutes: 5
Unattended: ready
Lane: local-dev
Filed: 2026-12-06
Epic: shift-reliability
Phase: 4b
Blocked-by: draft/feature/pyautobrain/shift_reliability_p4a_drafted_expected_effects.md (same batch-conductor files; ship 4a first)

Source: shift 2026-12-06-pm (PyAutoMind#619, record `batches/2026-12-06-pm.md`); epic ledger `draft/feature/pyautobrain/shift_reliability_epic.md` (incident numbers below are the ledger's). Filed 2026-12-06 with human approval ("file as epic and then do them in auto mode"); revised 2026-12-06 after adversarial review and the human's rulings R1–R4 (recorded in the ledger). Runs via `--auto` `/start_dev` from a chat session, not via a shift: PyAutoBrain is an organ a shift never edits (`self_organ_why`).

## Background

Incident 11: close-out workers decided by themselves that worktree data
(simulated datasets, test-mode output) was regenerable before deleting it.

Corrected premise: `worktree_remove` (`@PyAutoBrain/bin/worktree.sh`) never
asks. It refuses on a dirty tree, and it deletes ignored files silently via
`git worktree remove --force`. So the worker's judgment happened before the
call (cleaning the tree to get past the refusal), and ignored data goes with
no check at all.

## Task (after the Gate clears)

1. An explicit, documented allowlist of regenerable paths, exactly as the
   human rules.
2. `worktree_remove` lists untracked and ignored files before removal; files
   on the allowlist go, anything else makes it refuse and name the paths.
3. Close-out templates point at the allowlist instead of letting the worker
   judge.
4. Tests as in the witness.
