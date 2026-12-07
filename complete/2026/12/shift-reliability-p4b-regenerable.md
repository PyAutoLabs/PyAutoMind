# shift-reliability-p4b-regenerable — worktree_remove regenerable-data allowlist

- Completed: 2026-12-07
- Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/821 (closed)
- PR: https://github.com/PyAutoLabs/PyAutoBrain/pull/822 — MERGED 53f89f6ac0 via human /prm (ci-verdict GREEN, pr_body_check OK)
- Epic: shift-reliability, phase 4b (ruling R9; R9a at merge)

## What shipped

- New `bin/worktree_regenerable.py`: lists every untracked and ignored file in a
  task worktree and sorts it against the allowlist — `simulated-dataset`
  (untracked `dataset/<type>/<name>/` folders that `bin/dataset_provenance.py`
  rules REGENERABLE, only in `clean_slate.sh`'s `DATASET_REPOS`),
  `test-mode-output` (`output/test_mode/**`, `test_report.md`, `test_results/**`,
  `test-results/**` at the repo root) and `tool-cache` (`__pycache__/`, `*.pyc`,
  `.pytest_cache/`, `.mypy_cache/`, `.ruff_cache/`, `.ipynb_checkpoints/`).
  Exit 0 = all allowlisted, 1 = `keep <path>` lines, 2 = check failed.
- `worktree_remove`: dirty check reads tracked changes only; untracked/ignored
  files go through the allowlist check, which deletes allowlisted files and
  refuses (naming the paths) on anything else.
- `agents/conductors/batch/closeout_template.md` step 9 cites the allowlist;
  workers never judge what is regenerable and never clean the tree to get past
  a refusal.
- 23 new tests (`tests/test_worktree_regenerable.py`); full suite 3443 passed.

## Rulings

- R9 (human 2026-12-07): simulated datasets and test-mode output are regenerable.
- R9a (human 2026-12-07, "Keep caches"): tool caches stay on the allowlist
  (https://github.com/PyAutoLabs/PyAutoBrain/pull/822#issuecomment-7482381753).

## Notes

- `worktree_remove` now refuses on any untracked or ignored file outside the
  allowlist — e.g. `build/`, `*.egg-info`, a local venv, `*.log`, `.jax_cache/`,
  other `output/` folders. Expect early close-out refusals; the refusal names
  the paths and the human decides.
- Deferred: `skills/prm/closeout.md` step 5 and `skills/prm/reference.md`
  "5. Worktree" should cite the allowlist instead of "look before you remove,
  and ask once". Filed as
  `draft/feature/pyautobrain/shift_reliability_p4b_prm_closeout_wording.md`.

## Original prompt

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
Status: active
Consequence: judge
Gate: the human rules which paths count as regenerable (simulated datasets, test-mode output, others) before any dev starts
Gate-cleared: 2026-12-07 — R9 (epic ledger)
Witness: `pytest tests/` in PyAutoBrain with new cases — on a fixture worktree, `worktree_remove` removes untracked or ignored files matching the ruled allowlist, and refuses (naming the paths) when any untracked or ignored file outside the allowlist would be deleted; close-out templates cite the allowlist instead of asking the worker to judge
Review-minutes: 5
Unattended: ready
Lane: local-dev
Filed: 2026-12-06
Issued: 2026-12-07
Epic: shift-reliability
Phase: 4b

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
