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
