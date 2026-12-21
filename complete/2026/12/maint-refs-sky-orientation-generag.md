Already fixed before this draft was filed. The hygiene `refs` scan re-filed the key from the 2026-12-17 ledger day, which predates the fix that merged on 2026-12-17 in autogalaxy_workspace#295 (record `complete/2026/12/sky-orientation-config-ref.md`). autogalaxy_workspace main (dc2c218) `scripts/guides/units/sky_orientation.py:195` names `config/general.yaml`, and the 2026-12-21 hygiene ledger (complete mode) no longer lists the key. No new change. Closed 2026-12-21 from the dashboard "Looks shipped — confirm" review.

## Original prompt

# Maintenance: dead or undocumented reference `config/generag.yaml` in autogalaxy_workspace/scripts/guide

Type: maintenance
Target: autogalaxy_workspace
Repos:
- autogalaxy_workspace
Difficulty: small
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-12-18
Consequence: glance
Witness: the key is absent from a fresh hygiene ledger day whose mode is complete
Review-minutes: 2
Lane: local-dev
Unattended: ready
Verified: 2026-12-18 2f372196 (autogalaxy_workspace)
Source-key: refs:autogalaxy_workspace:scripts/guides/units/sky_orientation.py:config/generag.yaml

**Re-check first.** Filed from the `hygiene:refs` source (published hygiene ledger, day 2026-12-17, 33.3 h old). Before any work, re-read the hygiene ledger (`batch maintain --dry-run --sources hygiene`): if the key is absent from the latest day and that mode is complete, close this draft as already fixed and stop; if the mode reads partial, check the file by hand before any edit.

Finding (`hygiene:refs`, key `refs:autogalaxy_workspace:scripts/guides/units/sky_orientation.py:config/generag.yaml`):
> dead or undocumented reference `config/generag.yaml` in autogalaxy_workspace/scripts/guides/units/sky_orientation.py

Previously filed and closed as `complete/2026/12/sky-orientation-config-ref.md`; the key is listed again — read that record before starting.

**Action.** Fix the dead reference (or name the undocumented folder) in this file.

Evidence:
```json
{
 "action": "fix the dead reference (or name the undocumented folder) in this file",
 "date": "2026-12-17",
 "mode": "refs",
 "mode_count": 1,
 "mode_status": "finding",
 "reference": "config/generag.yaml",
 "sha": "6555b8b11276d3548b1810faf59e8e84bab73c64"
}
```

Paths: `scripts/guides/units/sky_orientation.py`

**Tier rule (Phase 14.1).** `Consequence: glance` is this finding's floor and holds only while the fix stays on its own surface (the file the key names, `scripts/guides/units/sky_orientation.py` in autogalaxy_workspace: a text, comment or documentation edit). If your diff touches any other file, or changes what the code does, raise `Consequence:` to `judge` before shipping and say why in the PR; never lower it.

Never: release, rehearse, dispatch a release or build workflow, force, or add a quarantine entry. A fix in a repo whose `main` CI is red needs the human's corrective exception to ship (AUTONOMY.md).

<!-- maint-key: refs:autogalaxy_workspace:scripts/guides/units/sky_orientation.py:config/generag.yaml -->
<!-- filed 2026-12-18 by the maintenance writer (PyAutoBrain#733) -->
