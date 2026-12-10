Shipped by shift worker 2026-12-10-pm on 2026-12-10 as a Mind-data fix (no PR): in active.md, row cluster-tutorial-timing, the bare `- pr:` key for autolens_workspace_developer#149 is renamed to `- workspace-pr:`. That row was the only error in `scripts/lifecycle.py check`. With the rename the check reads OK (8 warnings, all already there). Verdict: https://github.com/PyAutoLabs/PyAutoMind/issues/633#issuecomment-7594146284

- batch: 2026-12-10-pm / maint_ci_pyautomind_lifecycle_drift
- verdict: https://github.com/PyAutoLabs/PyAutoMind/issues/633#issuecomment-7594146284

## Original prompt

# Maintenance: [red] ci_status: PyAutoMind/workflows/Lifecycle Drift — failure

Type: maintenance
Target: pyautomind
Repos:
- PyAutoMind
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
Source-key: ci:PyAutoMind:Lifecycle Drift

**Re-check first.** Filed from the `monitoring` source (published board, 0.6 h old). Before any work, re-read the Heart board (`batch maintain --dry-run --sources monitoring`): if the key is absent or green, close this draft as already fixed and stop.

Finding (`monitoring`, key `ci:PyAutoMind:Lifecycle Drift`):
> [red] ci_status: PyAutoMind/workflows/Lifecycle Drift — failure

Evidence:
```json
{
 "detail": {
  "conclusion": "failure",
  "created_at": "2026-12-10T16:13:16Z",
  "head_sha": "cd27537",
  "on_head": true,
  "status": "completed",
  "url": "https://api.github.com/repos/PyAutoLabs/PyAutoMind/actions/runs/48589961389"
 },
 "family": "ci_status",
 "fresh": true,
 "id": "ci_status:PyAutoMind/workflows/Lifecycle Drift:",
 "observed_at": "2026-12-10T16:15:43+00:00",
 "source": "snapshot.ci_status:PyAutoMind/workflows/Lifecycle Drift",
 "status": "red"
}
```

Paths: `workflows/Lifecycle Drift`

**Tier rule (Phase 14.1).** `Consequence: glance` is this finding's floor and holds only while the fix stays on its own surface (the code the red workflow runs in PyAutoMind), which excludes `.github/workflows/`, dependency pins and public names. If your diff touches any of those, or another repo, raise `Consequence:` to `judge` before shipping and say why in the PR; never lower it.

Never: release, rehearse, dispatch a release or build workflow, force, or add a quarantine entry. A fix in a repo whose `main` CI is red needs the human's corrective exception to ship (AUTONOMY.md).

<!-- maint-key: ci:PyAutoMind:Lifecycle Drift -->
<!-- filed 2026-12-10 by the maintenance writer (PyAutoBrain#733) -->
