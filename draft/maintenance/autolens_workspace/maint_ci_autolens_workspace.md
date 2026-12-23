# Maintenance: [yellow] ci_status: autolens_workspace — CI in_progress

Type: maintenance
Target: autolens_workspace
Repos:
- autolens_workspace
Difficulty: small
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-12-23
Consequence: judge
Witness: the key is absent, or green, on a fresh Heart board read
Review-minutes: 9
Lane: any
Unattended: ready
Source-key: ci:autolens_workspace

**Re-check first.** Filed from the `monitoring` source (published board, 0.4 h old). Before any work, re-read the Heart board (`batch maintain --dry-run --sources monitoring`): if the key is absent or green, close this draft as already fixed and stop.

Finding (`monitoring`, key `ci:autolens_workspace`):
> [yellow] ci_status: autolens_workspace — CI in_progress

Evidence:
```json
{
 "detail": {},
 "family": "ci_status",
 "fresh": true,
 "id": "autolens_workspace:ci",
 "observed_at": "2026-12-23T10:11:12+00:00",
 "source": "snapshot.ci_status",
 "status": "yellow"
}
```

**Tier.** `Consequence: judge` is this finding's floor; never lower it.

Never: release, rehearse, dispatch a release or build workflow, force, or add a quarantine entry. A fix in a repo whose `main` CI is red needs the human's corrective exception to ship (AUTONOMY.md).

<!-- maint-key: ci:autolens_workspace -->
<!-- filed 2026-12-23 by the maintenance writer (PyAutoBrain#733) -->
