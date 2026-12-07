## pr-body-cross-task-guard
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/819
- completed: 2026-12-07
- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/820
- library-pr: https://github.com/PyAutoLabs/PyAutoMind/pull/623
- Summary: parallel ship sub-agents swapped PR bodies through a fixed `scratchpad/pr_body.md` (PyAutoBrain#814 and #817 went out with siblings' bodies; merging #817 wrongly closed #816). New `bin/pr_body_check.py` (with `tests/test_pr_body_check.py`) verifies a PR body closes exactly the task's issue (`#N`, `owner/repo#N`, full URL); ship_library, ship_workspace and prm.md now write bodies to a `mktemp` file and run the check before `gh pr create`; create_issue writes issue bodies to a `mktemp` file too.
- Note: the `--allow-none` flag (for PRs in a repo other than the issue's, which carry no closing keyword) was an addition beyond the approved plan.
- Note: the create_issue skill was already 221 lines, over the skill line-count check, before this change; the edit was kept line-neutral.
- Merged via human /prm 2026-12-07 after ci-verdict GREEN (Brain ab922259db, Mind a359e6ba83). Consequence judge: no shadow row.

## Original prompt

# PR bodies swap between parallel tasks through a fixed scratch file

Type: bug
Target: PyAutoBrain
Repos:
- PyAutoBrain
- PyAutoMind
Difficulty: small
Autonomy: supervised
Priority: high
Status: draft
Filed: 2026-12-07
Issued: 2026-12-07
Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/819
Consequence: judge
Witness: `bin/pr_body_check.py` tests pass for right issue (exit 0), wrong issue, no closing keyword, two issues (exit 1), and the cross-repo `owner/repo#N` and full-URL forms; `pytest tests/ -q` is green in PyAutoBrain.
Review-minutes: 10
Unattended: never
Lane: local-dev

## Incident (2026-12-07)

Parallel sub-agents running ship_library wrote PR descriptions to the same
fixed file in a shared session scratchpad (`scratchpad/pr_body.md`).

- PyAutoBrain#814 (closes #811) went out with #813's body ("Closes #810").
- PyAutoBrain#817 (closes #815) went out with #818's body ("Closes #816").
  Merging #817 wrongly closed #816, which was reopened by hand.

Issue bodies (`issue_body.md`, same pattern) happened not to swap.
Correction comments are already on #814 and #817.

## Plan

1. New `bin/pr_body_check.py --body-file F --issue <owner/repo#N | issue URL>`
   in PyAutoBrain. It parses GitHub closing keywords
   (close/closes/closed/fix/fixes/fixed/resolve/resolves/resolved,
   case-insensitive) followed by `#N`, `owner/repo#N` or a full issue URL.
   Same-repo `#N` resolves to the given repo. Exit 0 only when the set of
   closed issues is exactly {the task's issue}; otherwise exit 1, printing what
   was found and what was expected. Tests use synthetic repo names.
2. `skills/ship_library` and `skills/ship_workspace`: write the PR body to a
   `mktemp` file (never a fixed name, since the scratchpad may be shared by
   parallel sessions), run `pr_body_check.py` against the task's `issue:` from
   its active.md row, then `gh pr create --body-file`. A refusal stops the
   ship. After create, confirm `gh pr view --json body` passes the same check.
3. `skills/prm`: before `gh pr merge`, pipe the live PR body through
   `pr_body_check.py --issue <task issue>`; a mismatch stops the merge and is
   reported so the human fixes the description.
4. PyAutoMind `skills/create_issue`: one-line rule that issue bodies go to a
   `mktemp` file, never a fixed scratch name.

Slug: `pr-body-cross-task-guard`; branch `feature/pr-body-cross-task-guard`.
