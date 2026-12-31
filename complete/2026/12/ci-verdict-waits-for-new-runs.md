# ci-verdict waits for the checks of a new push or pull request

Shipped 2026-12-31, merged on the human's `/prm`. From the cloud shift 2026-12-30-pm; reviewed independently until no blockers remained. PyAutoLabs/PyAutoBrain#984. No issue.

- **Push time.** The 120 s wait now also counts from the time the PR's branch got the commit, read from the repository's `activity`.
- **Older runs, found in review.** A verdict which would be GREEN is PENDING (`new-runs-awaited`) for up to 120 s after the last push, opening, reopening or ready mark, until a run made after that event is there. PyAutoMind#668, replayed from its real data, read GREEN too early before.

**Still possible:** GREEN too early if the machine's clock is over 60 s slow, if a manual or scheduled run starts in the wait, or if `activity` cannot be read after a force-push. `skills/prm/prm.md` step 2 does not name the new wait yet, and the watcher's `pr_health` does not have it.

**Not checked:** a live pull request in its first 120 s, or one from a fork.

## Original prompt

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

Count from the push instead. The date of the commit does not show it, so find a source that `gh api` REST offers, for example the time the PR's head last changed or the start of the oldest check suite. If none can be read, keep the present behaviour. The code is `bin/ci_verdict.py`.

The human said yes on 28 December 2026 (question 5 of PyAutoMind#670).

<!-- formalised by the Intake (Conception) Agent on 2026-12-28 from file:/tmp/claude-0/s/430080212897/scratchpad/file/civ.md -->
