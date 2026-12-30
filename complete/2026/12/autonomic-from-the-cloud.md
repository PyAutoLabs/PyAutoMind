- completed: 2026-12-30
- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/983

Asked for in chat ("Merge last night prs and then do thebautonomic work"), and merged on the human's command in chat ("1 do that now").

- **What changed:** `/shift --cloud` and `pyauto-brain autonomic` let the cloud chat that starts a shift supervise it: one plan with shares, one writer and one pull request per repository, health checks over git, and one record to rule on. It merges, releases and acknowledges nothing (`AUTONOMY.md`, amendment of 2026-12-30).
- **Also:** the session bootstrap runs once per container and not before every verb (8.6 s to 0.4 s).
- **Not done:** no shift with real workers has run under it, and nobody else has reviewed it.
