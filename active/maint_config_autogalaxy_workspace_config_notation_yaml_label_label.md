# Maintenance: library config key `label.label.mass_ap` is absent from autogalaxy_workspace/config/notati

Type: maintenance
Target: autogalaxy_workspace
Repos:
- autogalaxy_workspace
Difficulty: small
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-12-21
Consequence: judge
Witness: the key is absent from a fresh hygiene ledger day whose mode is complete
Review-minutes: 9
Lane: local-dev
Unattended: ready
Issued: 2026-12-23
Verified: 2026-12-23 63f467eb (autogalaxy_workspace)
Source-key: config:autogalaxy_workspace:config/notation.yaml:label.label.mass_ap

**Re-check first.** Filed from the `hygiene:config` source (published hygiene ledger, day 2026-12-21, 15.6 h old). Before any work, re-read the hygiene ledger (`batch maintain --dry-run --sources hygiene`): if the key is absent from the latest day and that mode is complete, close this draft as already fixed and stop; if the mode reads partial, check the file by hand before any edit.

Finding (`hygiene:config`, key `config:autogalaxy_workspace:config/notation.yaml:label.label.mass_ap`):
> library config key `label.label.mass_ap` is absent from autogalaxy_workspace/config/notation.yaml

**Action.** Align the workspace config with the library: add the missing key with the workspace's own default (cite it), or delete the orphan file once nothing reads it; if the workspace omits the key on purpose, say so.

Evidence:
```json
{
 "action": "align the workspace config with the library: add the missing key with the workspace's own default (cite it), or delete the orphan file once nothing reads it; if the workspace omits the key on purpose, say so",
 "date": "2026-12-21",
 "mode": "config",
 "mode_count": 6,
 "mode_status": "finding",
 "reference": "label.label.mass_ap",
 "sha": "7b4af015d4a5e3f1861b8ea8400041e8ce909717"
}
```

Paths: `config/notation.yaml`

**Tier.** `Consequence: judge` is this finding's floor; never lower it.

Never: release, rehearse, dispatch a release or build workflow, force, or add a quarantine entry. A fix in a repo whose `main` CI is red needs the human's corrective exception to ship (AUTONOMY.md).

<!-- maint-key: config:autogalaxy_workspace:config/notation.yaml:label.label.mass_ap -->
<!-- filed 2026-12-21 by the maintenance writer (PyAutoBrain#733) -->
