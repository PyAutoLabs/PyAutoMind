# Maintenance: [red] ci_status: PyAutoPulse/workflows/Pages Dashboard — failure

Type: maintenance
Target: pyautopulse
Repos:
- PyAutoPulse
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-11-28
Consequence: glance
Witness: the key is absent, or green, on a fresh Heart board read
Review-minutes: 3
Lane: any
Unattended: ready
Source-key: ci:PyAutoPulse:Pages Dashboard

**Re-check first.** Filed from the `monitoring` source (published board, 1.0 h old). Before any work, re-read the Heart board (`batch maintain --dry-run --sources monitoring`): if the key is absent or green, close this draft as already fixed and stop.

Finding (`monitoring`, key `ci:PyAutoPulse:Pages Dashboard`):
> [red] ci_status: PyAutoPulse/workflows/Pages Dashboard — failure

Evidence:
```json
{
 "detail": {
  "conclusion": "failure",
  "created_at": "2026-11-28T12:33:40Z",
  "head_sha": "f416e85",
  "on_head": true,
  "status": "completed",
  "url": "https://api.github.com/repos/PyAutoLabs/PyAutoPulse/actions/runs/46145268475"
 },
 "family": "ci_status",
 "fresh": true,
 "id": "ci_status:PyAutoPulse/workflows/Pages Dashboard:",
 "observed_at": "2026-11-28T13:52:28+00:00",
 "source": "snapshot.ci_status:PyAutoPulse/workflows/Pages Dashboard",
 "status": "red"
}
```

Paths: `workflows/Pages Dashboard`

**Tier rule (Phase 14.1).** `Consequence: glance` is this finding's floor and holds only while the fix stays on its own surface (the code the red workflow runs in PyAutoPulse), which excludes `.github/workflows/`, dependency pins and public names. If your diff touches any of those, or another repo, raise `Consequence:` to `judge` before shipping and say why in the PR; never lower it.

Never: release, rehearse, dispatch a release or build workflow, force, or add a quarantine entry. A fix in a repo whose `main` CI is red needs the human's corrective exception to ship (AUTONOMY.md).

<!-- maint-key: ci:PyAutoPulse:Pages Dashboard -->
<!-- filed 2026-11-28 by the maintenance writer (PyAutoBrain#733) -->

## Outcome (2026-11-29, shift 2026-11-29-pm)

- Status: complete (verdict, no code change)
- verdict: https://github.com/PyAutoLabs/PyAutoPulse/issues/98
- Premise check: unknown (nothing checkable resolved). The re-check (`batch maintain --dry-run --sources monitoring`) still showed the key red, so the task went ahead.
- Cause: the transient deploy-pages artifact race (PyAutoMemory#155). `upload-pages-artifact` succeeded, then `deploy-pages` saw 0 artifacts. 6 of the last 30 Pages Dashboard runs failed this way. The same error hits Insight, Nerves, Hands and Memory.
- Action: `gh run rerun --failed` failed with "Multiple artifacts named github-pages" because the single-job workflow re-uploads. A `workflow_dispatch` on main `f416e85` (run 46259557111) passed.
- Witness: a fresh local Heart tick at 2026-11-29T11:55:44Z reads `ci_status:PyAutoPulse/workflows/Pages Dashboard` as green (run 46259557111, success, on_head).
- Durable fix: `draft/bug/pyautomemory/pages_dashboard_deploy_artifact_race_retry.md` (judge). Note queued: widen to Nerves and Hands, and retry inside the job.
