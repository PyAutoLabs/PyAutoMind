# Maintenance: adjacent docstrings in autolens_workspace/scripts/point_source/features/fluxes.py

Type: maintenance
Target: autolens_workspace
Repos:
- autolens_workspace
Difficulty: small
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-11-28
Consequence: glance
Witness: the key is absent from a fresh hygiene ledger day whose mode is complete
Review-minutes: 3
Lane: local-dev
Unattended: ready
Issued: 2026-11-28
Verified: 2026-11-28 929992ef (autolens_workspace)
Source-key: docstrings:autolens_workspace:scripts/point_source/features/fluxes.py:adjacent-docstrings

**Re-check first.** Filed from the `hygiene:docstrings` source (published hygiene ledger, day 2026-11-28, 14.9 h old). Before any work, re-read the hygiene ledger (`batch maintain --dry-run --sources hygiene`): if the key is absent from the latest day and that mode is complete, close this draft as already fixed and stop; if the mode reads partial, check the file by hand before any edit.

Finding (`hygiene:docstrings`, key `docstrings:autolens_workspace:scripts/point_source/features/fluxes.py:adjacent-docstrings`):
> adjacent docstrings in autolens_workspace/scripts/point_source/features/fluxes.py

**Action.** Merge or remove the adjacent docstrings in this file.

Evidence:
```json
{
 "action": "merge or remove the adjacent docstrings in this file",
 "date": "2026-11-28",
 "mode": "docstrings",
 "mode_count": 4,
 "mode_status": "finding",
 "reference": "adjacent-docstrings",
 "sha": "3534eb935f84b0f64f4794d66a95b7faaedfb8f1"
}
```

Paths: `scripts/point_source/features/fluxes.py`

**Tier rule (Phase 14.1).** `Consequence: glance` is this finding's floor and holds only while the fix stays on its own surface (the file the key names, `scripts/point_source/features/fluxes.py` in autolens_workspace: a text, comment or documentation edit). If your diff touches any other file, or changes what the code does, raise `Consequence:` to `judge` before shipping and say why in the PR; never lower it.

Never: release, rehearse, dispatch a release or build workflow, force, or add a quarantine entry. A fix in a repo whose `main` CI is red needs the human's corrective exception to ship (AUTONOMY.md).

<!-- maint-key: docstrings:autolens_workspace:scripts/point_source/features/fluxes.py:adjacent-docstrings -->
<!-- filed 2026-11-28 by the maintenance writer (PyAutoBrain#733) -->

## Answers from the human
- Q46 (2026-11-28, shift 2026-11-28-pm question on autolens_workspace#706): 1, share the repo: the human-approved conflict-override already covers this task; the worker guard ignoring overrides is a bug, filed. https://github.com/PyAutoLabs/autolens_workspace/issues/706#issuecomment-7242356011
