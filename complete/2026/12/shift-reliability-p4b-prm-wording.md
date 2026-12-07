## shift-reliability-p4b-prm-wording
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/823
- completed: 2026-12-07
- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/824
- epic: shift-reliability (phase 4b follow-up)
- summary: the /prm close-out text now cites the `bin/worktree_regenerable.py` allowlist (rulings R9 + R9a). `skills/prm/closeout.md` step 5 and `skills/prm/reference.md` "### 5. Worktree" say: run `worktree_remove`; on a refusal, quote the named paths with sizes and ask the human once. The worker never judges what is regenerable and never cleans the tree to get past a refusal. The old `du -sh` / `--ignored` "look before you remove" probe is gone. `skills/prm/prm.md` step 6 names the allowlist refusal as the data-products guard, still /prm's only question.
- verification: witness held (`grep -n "worktree_regenerable"` hits closeout.md + reference.md on main); PyAutoBrain 3443 passed, 1 skipped; Heart dev readiness GREEN; CI green 2/2 (pytest 3.12, 3.13).
- merged: b68b8e5e5a via human /prm 2026-12-07 (ci-verdict GREEN, pr_body_check OK).

## Original prompt

# Shift reliability 4b follow-up: /prm close-out step 5 cites the regenerable allowlist

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
Themes:
- mind-workflow
Difficulty: trivial
Autonomy: supervised
Priority: normal
Status: active
Consequence: glance
Witness: `grep -n "worktree_regenerable" skills/prm/closeout.md skills/prm/reference.md` hits both files, and neither step 5 still tells the worker to "look before you remove, and ask once if anything real is there"
Review-minutes: 5
Unattended: ready
Lane: any
Filed: 2026-12-07
Issued: 2026-12-07
Epic: shift-reliability
Phase: 4b-follow-up

Source: split out of `shift-reliability-p4b-regenerable` at close-out — shipped in
`complete/2026/12/shift-reliability-p4b-regenerable.md` (PyAutoBrain#822,
53f89f6ac0); this is the part the PR deferred because `skills/prm/` was open in
task `pr-body-cross-task-guard`.

## What to change

`worktree_remove` now lists every untracked and ignored file, deletes those on
the allowlist in `bin/worktree_regenerable.py` (rulings R9 + R9a: simulated
datasets, test-mode output, tool caches) and refuses, naming the paths, on
anything else. The /prm close-out text still predates that:

- `skills/prm/closeout.md` step 5 ("Worktree").
- `skills/prm/reference.md` "### 5. Worktree" — the "Look before you remove, and
  ask once if anything real is there" block with its `du -sh` / `--ignored`
  probe.

Point both at the allowlist: run `worktree_remove`; on a refusal, quote the
`keep <path>` lines (with sizes) in the ledger and stop — never delete by hand
or clean the tree to get past it. Mirror the wording of
`agents/conductors/batch/closeout_template.md` step 9.
