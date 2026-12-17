## Summary
The sky orientation guide told users to set `fits: default_orientation: native` in `config/generag.yaml`, a file that does not exist. It now names `config/general.yaml`, which PyAutoArray reads the setting from. Merged 2026-12-17 in https://github.com/PyAutoLabs/autogalaxy_workspace/pull/295 (issue https://github.com/PyAutoLabs/autogalaxy_workspace/issues/294).

## Changed
- `scripts/guides/units/sky_orientation.py`: one file name in a docstring. No code changed.

## Verification
- Witness, run by an independent close-out session on PR head c906202390: a hygiene ledger day built from a local `refs` scan. The mode is complete and the key is absent. The same scan on `main` before the merge reported the key. The published ledger day clears at the next board run.
- PR CI was green (8 of 8 checks). The scoped Heart dev-ship verdict was green.

## Follow-up
- `welcome.py:47` has the same typo (`config/visualize/generag.yaml`). It was outside this task's one-file limit, the `refs` scan does not read that file, and no prompt is filed for it.
- `notebooks/guides/units/sky_orientation.ipynb` keeps the old name until the next release regenerates it.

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
Filed: 2026-12-17
Consequence: glance
Witness: the key is absent from a fresh hygiene ledger day whose mode is complete
Review-minutes: 2
Lane: local-dev
Unattended: ready
Issued: 2026-12-17
Verified: 2026-12-17 3d8d0d16 (autogalaxy_workspace)
Source-key: refs:autogalaxy_workspace:scripts/guides/units/sky_orientation.py:config/generag.yaml

**Re-check first.** Filed from the `hygiene:refs` source (published hygiene ledger, day 2026-12-17, 20.5 h old). Before any work, re-read the hygiene ledger (`batch maintain --dry-run --sources hygiene`): if the key is absent from the latest day and that mode is complete, close this draft as already fixed and stop; if the mode reads partial, check the file by hand before any edit.

Finding (`hygiene:refs`, key `refs:autogalaxy_workspace:scripts/guides/units/sky_orientation.py:config/generag.yaml`):
> dead or undocumented reference `config/generag.yaml` in autogalaxy_workspace/scripts/guides/units/sky_orientation.py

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
<!-- filed 2026-12-17 by the maintenance writer (PyAutoBrain#733) -->
