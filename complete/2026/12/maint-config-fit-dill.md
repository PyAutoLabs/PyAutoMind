Shift 2026-12-03-pm maintenance task: hygiene config finding `config:autolens_workspace:config/general.yaml:output.fit_dill` (a library config key missing downstream).

## What shipped
- **autolens_workspace#728** (merged 2026-12-03 by human /prm): `output.fit_dill: false` added first under `output:` in `config/general.yaml`, mirroring PyAutoLens's default. No library reads the key, so no behaviour change. Hygiene config check clean on the branch.

## Follow-up (not filed)
The key is dead in every library; removing it from PyAutoLens and then the workspace is the cleaner fix.

## Original prompt

# Maintenance: library config key `output.fit_dill` is absent from autolens_workspace/config/general.yaml

Type: maintenance
Target: autolens_workspace
Repos:
- autolens_workspace
Difficulty: small
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-11-30
Consequence: judge
Witness: the key is absent from a fresh hygiene ledger day whose mode is complete
Review-minutes: 9
Lane: local-dev
Unattended: ready
Issued: 2026-12-03
Verified: 2026-12-03 e41c2cd9 (autolens_workspace)
Source-key: config:autolens_workspace:config/general.yaml:output.fit_dill

**Re-check first.** Filed from the `hygiene:config` source (published hygiene ledger, day 2026-11-30, 17.7 h old). Before any work, re-read the hygiene ledger (`batch maintain --dry-run --sources hygiene`): if the key is absent from the latest day and that mode is complete, close this draft as already fixed and stop; if the mode reads partial, check the file by hand before any edit.

Finding (`hygiene:config`, key `config:autolens_workspace:config/general.yaml:output.fit_dill`):
> library config key `output.fit_dill` is absent from autolens_workspace/config/general.yaml

**Action.** Align the workspace config with the library: add the missing key with the workspace's own default (cite it), or delete the orphan file once nothing reads it; if the workspace omits the key on purpose, say so.

Evidence:
```json
{
 "action": "align the workspace config with the library: add the missing key with the workspace's own default (cite it), or delete the orphan file once nothing reads it; if the workspace omits the key on purpose, say so",
 "date": "2026-11-30",
 "mode": "config",
 "mode_count": 1,
 "mode_status": "finding",
 "reference": "output.fit_dill",
 "sha": "ae943743d9b7a4aa71ec436934f227397e7b30fc"
}
```

Paths: `config/general.yaml`

**Tier.** `Consequence: judge` is this finding's floor; never lower it.

Never: release, rehearse, dispatch a release or build workflow, force, or add a quarantine entry. A fix in a repo whose `main` CI is red needs the human's corrective exception to ship (AUTONOMY.md).

<!-- maint-key: config:autolens_workspace:config/general.yaml:output.fit_dill -->
<!-- filed 2026-11-30 by the maintenance writer (PyAutoBrain#733) -->
