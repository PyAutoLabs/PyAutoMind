# Maintenance: [red] ci_status: PyAutoMemory/workflows/Dashboard — failure

Type: maintenance
Target: pyautomemory
Repos:
- PyAutoMemory
Difficulty: small
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-12-10
Consequence: glance
Witness: the key is absent, or green, on a fresh Heart board read
Review-minutes: 2
Lane: any
Unattended: ready
Source-key: ci:PyAutoMemory:Dashboard

**Re-check first.** Filed from the `monitoring` source (published board, 0.6 h old). Before any work, re-read the Heart board (`batch maintain --dry-run --sources monitoring`): if the key is absent or green, close this draft as already fixed and stop.

Finding (`monitoring`, key `ci:PyAutoMemory:Dashboard`):
> [red] ci_status: PyAutoMemory/workflows/Dashboard — failure

Previously filed and closed as `complete/2026/11/maint_ci_pyautomemory_dashboard.md`; the key is listed again — read that record before starting.

Evidence:
```json
{
 "detail": {
  "conclusion": "failure",
  "created_at": "2026-12-09T15:24:19Z",
  "head_sha": "123d5cc",
  "on_head": true,
  "status": "completed",
  "url": "https://api.github.com/repos/PyAutoLabs/PyAutoMemory/actions/runs/48335864329"
 },
 "family": "ci_status",
 "fresh": true,
 "id": "ci_status:PyAutoMemory/workflows/Dashboard:",
 "observed_at": "2026-12-10T16:15:42+00:00",
 "source": "snapshot.ci_status:PyAutoMemory/workflows/Dashboard",
 "status": "red"
}
```

Paths: `workflows/Dashboard`

**Tier rule (Phase 14.1).** `Consequence: glance` is this finding's floor and holds only while the fix stays on its own surface (the code the red workflow runs in PyAutoMemory), which excludes `.github/workflows/`, dependency pins and public names. If your diff touches any of those, or another repo, raise `Consequence:` to `judge` before shipping and say why in the PR; never lower it.

Never: release, rehearse, dispatch a release or build workflow, force, or add a quarantine entry. A fix in a repo whose `main` CI is red needs the human's corrective exception to ship (AUTONOMY.md).

<!-- maint-key: ci:PyAutoMemory:Dashboard -->
<!-- filed 2026-12-10 by the maintenance writer (PyAutoBrain#733) -->

## Outcome (2026-12-10, shift 2026-12-10-pm)

- Status: complete (verdict, no code change)
- verdict: https://github.com/PyAutoLabs/PyAutoMemory/issues/155#issuecomment-7594117734
- Premise check: unknown (nothing checkable resolved). The re-check of the published board still showed the key red, but that read (16:15Z) was older than the latest run.
- Cause: the same transient GitHub Pages race as complete/2026/11/maint_ci_pyautomemory_dashboard.md. Runs 48335864329 and 48326878696 (2026-12-09) failed in `deploy-pages` with "No artifacts named github-pages". 7 of the last 60 Dashboard runs failed.
- Action: none needed. The next push run, 48596612100 (head 223a4ad, 2026-12-10T16:44Z), passed.
- Witness: a fresh local Heart tick at 2026-12-10T17:13:46Z reads `ci_status:PyAutoMemory/workflows/Dashboard` as green (`success`, on head 223a4ad).
- Durable fix (a deploy-pages retry in `.github/workflows/`) is judge tier and stays on PyAutoMemory#155.
