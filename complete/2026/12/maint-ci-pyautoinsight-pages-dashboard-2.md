Self-healed, no fix recorded (as with the earlier close-out `complete/2026/12/maint_ci_pyautoinsight_pages_dashboard.md`). The PyAutoInsight "Pages Dashboard" failure that re-filed this key has not recurred: the last four runs (through 2026-12-21T12:48Z) succeeded, and the published monitoring board (2026-12-21) no longer lists `ci:PyAutoInsight:Pages Dashboard`. This is the second recurrence of the same key, so the cause is still unknown. Closed 2026-12-21 from the dashboard "Looks shipped — confirm" review.

## Original prompt

# Maintenance: [red] ci_status: PyAutoInsight/workflows/Pages Dashboard — failure

Type: maintenance
Target: pyautoinsight
Repos:
- PyAutoInsight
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
Source-key: ci:PyAutoInsight:Pages Dashboard

**Re-check first.** Filed from the `monitoring` source (published board, 0.6 h old). Before any work, re-read the Heart board (`batch maintain --dry-run --sources monitoring`): if the key is absent or green, close this draft as already fixed and stop.

Finding (`monitoring`, key `ci:PyAutoInsight:Pages Dashboard`):
> [red] ci_status: PyAutoInsight/workflows/Pages Dashboard — failure

Previously filed and closed as `complete/2026/12/maint_ci_pyautoinsight_pages_dashboard.md`; the key is listed again — read that record before starting.

Evidence:
```json
{
 "detail": {
  "conclusion": "failure",
  "created_at": "2026-12-10T14:44:15Z",
  "head_sha": "727a0a7",
  "on_head": true,
  "status": "completed",
  "url": "https://api.github.com/repos/PyAutoLabs/PyAutoInsight/actions/runs/48571440687"
 },
 "family": "ci_status",
 "fresh": true,
 "id": "ci_status:PyAutoInsight/workflows/Pages Dashboard:",
 "observed_at": "2026-12-10T16:15:42+00:00",
 "source": "snapshot.ci_status:PyAutoInsight/workflows/Pages Dashboard",
 "status": "red"
}
```

Paths: `workflows/Pages Dashboard`

**Tier rule (Phase 14.1).** `Consequence: glance` is this finding's floor and holds only while the fix stays on its own surface (the code the red workflow runs in PyAutoInsight), which excludes `.github/workflows/`, dependency pins and public names. If your diff touches any of those, or another repo, raise `Consequence:` to `judge` before shipping and say why in the PR; never lower it.

Never: release, rehearse, dispatch a release or build workflow, force, or add a quarantine entry. A fix in a repo whose `main` CI is red needs the human's corrective exception to ship (AUTONOMY.md).

<!-- maint-key: ci:PyAutoInsight:Pages Dashboard -->
<!-- filed 2026-12-10 by the maintenance writer (PyAutoBrain#733) -->

**Shift 2026-12-10-pm verdict (PyAutoInsight#48).** The failure is the transient deploy-pages artifact race (fixed 2026-12-10: `complete/2026/12/pages-deploy-retry.md`), not Insight code. The fresh dispatch was refused with HTTP 500, so the key was still red at hand-off. To clear it, dispatch `pages_dashboard.yml` once (never rerun), or wait for the next refresh that commits. Then close this draft on a green Heart read.

**2026-12-10, after the fix merged (PyAutoInsight#49).** `pages_dashboard.yml` was dispatched on main at the merge commit and deployed green (run 48648892159). The key should read green on the next Heart board refresh.
