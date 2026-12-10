# Pages dashboards fail on a deploy-pages artifact race: add a retry (Memory, Pulse, Insight)

Type: bug
Target: PyAutoMemory
Repos:
- PyAutoMemory
- PyAutoPulse
- PyAutoInsight
Difficulty: small
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-11-28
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
