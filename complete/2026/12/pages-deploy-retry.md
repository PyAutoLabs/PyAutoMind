From the 2026-12-10-pm shift review (`Science/scratch/shift_review_2026-12-10/`): the deploy-pages artifact race took four of seven maintenance slots in that shift and had been found again by three shifts. Scope was widened at start_dev from the three organs the prompt named to every organ that uploads the Pages artifact and deploys in the same job. Attended session; plan approved in chat; human /prm the same evening.

- issue: https://github.com/PyAutoLabs/PyAutoMemory/issues/156
- completed: 2026-12-10
- library-pr: https://github.com/PyAutoLabs/PyAutoMemory/pull/157
- library-pr: https://github.com/PyAutoLabs/PyAutoEyes/pull/40
- library-pr: https://github.com/PyAutoLabs/PyAutoInsight/pull/49
- library-pr: https://github.com/PyAutoLabs/PyAutoPulse/pull/105
- library-pr: https://github.com/PyAutoLabs/PyAutoNerves/pull/225
- library-pr: https://github.com/PyAutoLabs/PyAutoHands/pull/352
- library-pr: https://github.com/PyAutoLabs/PyAutoMind/pull/634
- library-pr: https://github.com/PyAutoLabs/PyAutoCortex/pull/114
- library-pr: https://github.com/PyAutoLabs/PyAutoGut/pull/34

- What shipped: in each of the nine workflows, `continue-on-error: true` on the `deployment` step, a 30 s wait when it failed, a `deployment_retry` step running `actions/deploy-pages@v4` again on the same artifact, and the environment URL falling back to the retry's output. One file per repo, +12/−1, the PyAutoBrain#851 pattern. Memory, Nerves, Hands and Gut keep their existing `if: github.ref == 'refs/heads/main'` on the new steps.
- Not touched: the four organs that deploy in a second job (PyAutoHeart, PyAutoBroca, PyAutoDNA, PyAutoEars), which failed 0 of their last 126 runs.
- Measured before the fix: the nine workflows failed 66 of their last 320 runs (Pulse 13, Insight 12, Mind 9, Memory 8, Nerves 8, Gut 7, Hands 6, Eyes 3, Cortex 0). The cause of each failure was not read run by run.
- Gates: Heart dev-ship GREEN for eight repos. PyAutoGut reads STALE by policy ("not polled by Heart"); its PR was opened on the human's OK. PyAutoCortex#114 had no CI check on its head; the human waived that at /prm. The other eight were `ci-verdict` GREEN.
- After the merges all nine workflows deployed green on their merge commits (eight dispatched once, PyAutoHands on its schedule). In every run the first deploy succeeded and the retry steps were skipped. PyAutoInsight and PyAutoMemory, red on main before, are green.
- Witness still open: no `Found 0 artifact(s)` failure in the next 20 runs per repo, read from the Heart board. The retry path has not been seen to fire.
- Trap: the comment copied from PyAutoBrain#851 carried a Brain-only statistic ("4 of 8 runs"); it was reworded before the push.
- Trap: a task spanning nine organs held 42 backlog drafts by its claims for the two hours it was open.

- pending-release: PyAutoNerves@https://github.com/PyAutoLabs/PyAutoNerves/pull/225

## Original prompt

# Pages dashboards fail on a deploy-pages artifact race: add a retry (Memory, Pulse, Insight)

Type: bug
Target: PyAutoMemory
Repos:
- PyAutoMemory
- PyAutoEyes
- PyAutoInsight
- PyAutoPulse
- PyAutoNerves
- PyAutoHands
- PyAutoMind
- PyAutoCortex
- PyAutoGut
Difficulty: small
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-11-28
Issued: 2026-12-10
Epic: autonomous-orchestrators
Consequence: judge
Witness: each organ's Pages dashboard workflow retries `actions/deploy-pages` when it reports `Found 0 artifact(s)` / `No artifacts named "github-pages"` after a successful `upload-pages-artifact` (a short wait and up to 2 retries); over the next 20 scheduled runs per repo, no run fails with that error; workflow permissions unchanged
Review-minutes: 10
Lane: any
Unattended: never

Found by the trial maintenance shift 2026-11-28-pm (PyAutoMind#612; verdict on PyAutoMemory#155). The PyAutoMemory Dashboard red was a race: `upload-pages-artifact` finalised `github-pages` at 11:20:07.44Z, and `deploy-pages` reported `Found 0 artifact(s)` at 11:20:07.55Z. A re-run cleared it. It happened in 6 of the last 60 runs. The PyAutoInsight "Pages Dashboard" failure (11-26, 11-27) shows the same "No artifacts named github-pages" error, and the PyAutoPulse "Pages Dashboard" red is likely the same race.

Judge tier: it edits `.github/workflows/*` in three organs (human decision 2, 2026-11-27). One shared fix: a retry step, or a reusable workflow, across the three.

**Update (shift 2026-11-29-pm, PyAutoPulse#98).**
- The PyAutoPulse "Pages Dashboard" red is confirmed as the same race: run 46145268475, 6 of 30 runs.
- PyAutoNerves "Nerves Board" (46027093285) and PyAutoHands "Dashboard" (46024939750) fail with the same error. Widen the scope to those two organs.
- On PyAutoPulse, whose `pages_dashboard.yml` has a single `deploy` job, `gh run rerun --failed` re-uploads `github-pages`. `deploy-pages` then fails with "Multiple artifacts named github-pages … Artifact count is 2", so a rerun can never clear the red there. Only a fresh `workflow_dispatch` (run 46259557111) cleared it.
- The retry must sit **inside** the job: a short wait, then `deploy-pages` again on the same artifact, with no re-upload.


**Update (shift 2026-12-10-pm, PyAutoInsight#48).**
- PyAutoInsight "Pages Dashboard": 11 of the last 40 runs failed with this race, all 11 with the same signature. Latest: run 48571440687 on 727a0a7, where the 37,604-byte artifact was finalised and then `Found 0 artifact(s)`.
- The `workflow_dispatch` remedy can itself fail. The dispatch endpoint returned HTTP 500 three times (2026-12-10, about 16:40Z, githubstatus green), so the red could not be cleared from the shift. This adds weight to the in-job retry.

**Update (shift review, 2026-12-10).**
- Scope, measured: nine organs upload and deploy in one job, and none has a retry. Failures in each workflow's last 40 runs: PyAutoPulse 13, PyAutoInsight 12, PyAutoMind 9, PyAutoMemory 8, PyAutoNerves 8, PyAutoGut 7, PyAutoHands 6, PyAutoEyes 3, PyAutoCortex 0 (66 of 320). The cause of each failure was not read run by run.
- The four organs that deploy in a second job (PyAutoHeart, PyAutoBroca, PyAutoDNA, PyAutoEars) failed 0 of their last 126 runs. Leave them.
- Template: PyAutoBrain#851 (merged 2026-12-10) on `brain_board.yml`: `continue-on-error` on the deploy, a 30 s wait, one more `deploy-pages`, and the environment URL falling back to the retry step.
- The keys this task covers, named here so the maintenance writer stops filing them one by one: `ci:PyAutoEyes:Pages Dashboard`, `ci:PyAutoInsight:Pages Dashboard`, `ci:PyAutoMemory:Dashboard`, `ci:PyAutoPulse:Pages Dashboard`, `ci:PyAutoNerves:Nerves Board`, `ci:PyAutoHands:Dashboard`, `ci:PyAutoMind:Pages Dashboard`, `ci:PyAutoCortex:Pages Dashboard`, `ci:PyAutoGut:Gut Board`.

