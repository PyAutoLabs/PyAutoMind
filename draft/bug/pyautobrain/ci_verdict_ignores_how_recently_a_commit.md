# ci-verdict ignores how recently a commit was pushed

Type: bug
Target: PyAutoBrain
Repos:
- PyAutoBrain
Themes:
- ci-verdict
Difficulty: small
Autonomy: supervised
Priority: low
Status: formalised
Consequence: judge
Witness: a head whose commit is an hour old but which was pushed under 120 s ago, with only a successful outside check, reads PENDING; the same head reads its normal verdict 120 s after the push.
Review-minutes: 5
Unattended: ready
Lane: any

`ci-verdict` holds a head with no GitHub Actions run as PENDING for 120 s, so that it cannot read GREEN before Actions has registered (PyAutoBrain#974). The 120 s count from the **date of the commit**. If a commit was made some time ago and is pushed just now, the hold is already over, and the verdict can be GREEN too early.

Count from the push instead. The date of the commit does not show it, so find a source that `gh api` REST offers, for example the time the PR's head last changed or the start of the oldest check suite. If none can be read, keep the present behaviour. The code is `bin/ci_verdict.py`. Do this after PyAutoBrain#974 has merged.

The human said yes on 28 December 2026 (question 5 of PyAutoMind#670).

<!-- formalised by the Intake (Conception) Agent on 2026-12-28 from file:/tmp/claude-0/s/430080212897/scratchpad/file/civ.md -->
