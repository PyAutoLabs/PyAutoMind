- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/942
- completed: 2026-12-23
- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/943
- summary: Maintenance shifts still file findings that edit PyAutoMind files, but never name them or spend a cap slot on them, because no shift worker can commit there. `brief --check` says so when one is named by hand. The digest's Recovery line and the incident pages give a checkout as Heart's sentence and the machine, not the stored key whose `@` the mention protection removes.
- checked: full suite 5760 passed, 452 skipped, 0 failed (clean main: 5737 passed, 452 skipped). The regression tests fail on main's code. An independent subagent reviewed the diff twice.
- not verified: no real maintenance shift or digest was run with it.
- left as is: the Homeostasis page's "put off" count leaves out tasks that wait for a chat; the digest's counts them.

## Original prompt

# Maintenance shifts skip PyAutoMind code tasks; Recovery line reads in words

Type: bug
Target: pyautobrain
Repos:
- PyAutoBrain
Difficulty: small
Autonomy: supervised
Priority: normal
Status: active
Filed: 2026-12-23
Issued: 2026-12-23
Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/942
Consequence: judge
Witness: the two regression tests fail on main without the fix and pass with it
Review-minutes: 10
Lane: any
Unattended: never

Two small fixes in PyAutoBrain on one branch, ending with one open PR that the human merges.

1. Maintenance shifts must not be given PyAutoMind code tasks. `bin/worker_git_hooks/pre-commit`
   refuses every worker commit in PyAutoMind, and `bin/shift_ledger.py` accepts registry paths only,
   so a task that edits other PyAutoMind files cannot be finished in a shift (example:
   PyAutoMind#659, already shipped). Still file these findings, but `batch brief --new --maintenance`
   never names them or spends a cap slot on them. List them as passed over with a plain reason, and
   have `batch brief --check` say so if one is named by hand. Take the accepted paths from the
   ledger's own code. The hook, the ledger's accepted paths and every autonomy, Heart
   acknowledgement and merge rule stay as they are.
2. The shift digest's Recovery line prints "lib_behind:PyAutoArraylaptop and 2 more"; the stored key
   is "lib_behind:PyAutoArray@laptop". Print readable text such as "PyAutoArray: 3 commit(s) behind
   origin (laptop)" from the incident record, everywhere a person sees the raw key, without
   weakening the @mention protection.

Each fix has a regression test that fails without it. An independent review of the final diff.
