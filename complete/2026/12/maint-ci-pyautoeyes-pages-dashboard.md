Self-healed, no fix recorded. The PyAutoEyes "Pages Dashboard" workflow failure of 2026-12-09 (8b91e42) has not recurred: the last four runs (through 2026-12-21T11:14Z) succeeded, and the published monitoring board (2026-12-21) no longer lists `ci:PyAutoEyes:Pages Dashboard`. Closed 2026-12-21 from the dashboard "Looks shipped — confirm" review. The flag's cited record (the PyAutoInsight Pages Dashboard close-out) is a neighbour, not this task.

## Original prompt

# Maintenance: [red] ci_status: PyAutoEyes/workflows/Pages Dashboard — failure

Type: maintenance
Target: pyautoeyes
Repos:
- PyAutoEyes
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
Source-key: ci:PyAutoEyes:Pages Dashboard

**Re-check first.** Filed from the `monitoring` source (published board, 0.6 h old). Before any work, re-read the Heart board (`batch maintain --dry-run --sources monitoring`): if the key is absent or green, close this draft as already fixed and stop.

Finding (`monitoring`, key `ci:PyAutoEyes:Pages Dashboard`):
> [red] ci_status: PyAutoEyes/workflows/Pages Dashboard — failure

Evidence:
```json
{
 "detail": {
  "conclusion": "failure",
  "created_at": "2026-12-09T17:24:30Z",
  "head_sha": "8b91e42",
  "on_head": true,
  "status": "completed",
  "url": "https://api.github.com/repos/PyAutoLabs/PyAutoEyes/actions/runs/48361253351"
 },
 "family": "ci_status",
 "fresh": true,
 "id": "ci_status:PyAutoEyes/workflows/Pages Dashboard:",
 "observed_at": "2026-12-10T16:15:42+00:00",
 "source": "snapshot.ci_status:PyAutoEyes/workflows/Pages Dashboard",
 "status": "red"
}
```

Paths: `workflows/Pages Dashboard`

**Tier rule (Phase 14.1).** `Consequence: glance` is this finding's floor and holds only while the fix stays on its own surface (the code the red workflow runs in PyAutoEyes), which excludes `.github/workflows/`, dependency pins and public names. If your diff touches any of those, or another repo, raise `Consequence:` to `judge` before shipping and say why in the PR; never lower it.

Never: release, rehearse, dispatch a release or build workflow, force, or add a quarantine entry. A fix in a repo whose `main` CI is red needs the human's corrective exception to ship (AUTONOMY.md).

<!-- maint-key: ci:PyAutoEyes:Pages Dashboard -->
<!-- filed 2026-12-10 by the maintenance writer (PyAutoBrain#733) -->

**2026-12-10, after the fix merged (PyAutoEyes#40).** The cause was the deploy-pages artifact race, fixed in `complete/2026/12/pages-deploy-retry.md`. `pages_dashboard.yml` was dispatched on main at the merge commit and deployed green (run 48648888082). The key should read green on the next Heart board refresh.
