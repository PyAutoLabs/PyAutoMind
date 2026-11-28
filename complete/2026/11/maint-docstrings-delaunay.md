Merged autolens_workspace#707 (human /prm, 2026-11-28), from trial maintenance shift 2026-11-28-pm.

`scripts/imaging/features/pixelization/delaunay.py` no longer has adjacent top-level docstrings. 4 pairs were merged into 3 blocks, and two commented-out `mapper.pix_*_for_sub_slim_index` lines now name the attributes in the prose. Text only, +3/−12.

Decision taken (accepted at /prm): the targeted smoke timed out at the 300 s cap under machine load (about 33 on 12 cores from other sessions' science runs), so the worker re-ran it with a 900 s cap, and it passed in 621.9 s.

Independent review CLEAN; Heart GREEN; CI 8/8. The witness (the key gone from a fresh hygiene ledger day) is checked by the next ledger run.

Source-key: docstrings:autolens_workspace:scripts/imaging/features/pixelization/delaunay.py:adjacent-docstrings

## Original prompt

# Maintenance: adjacent docstrings in autolens_workspace/scripts/imaging/features/pixelization/delaunay.p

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
Verified: 2026-11-28 50bb34be (autolens_workspace)
Source-key: docstrings:autolens_workspace:scripts/imaging/features/pixelization/delaunay.py:adjacent-docstrings

**Re-check first.** Filed from the `hygiene:docstrings` source (published hygiene ledger, day 2026-11-28, 14.9 h old). Before any work, re-read the hygiene ledger (`batch maintain --dry-run --sources hygiene`): if the key is absent from the latest day and that mode is complete, close this draft as already fixed and stop; if the mode reads partial, check the file by hand before any edit.

Finding (`hygiene:docstrings`, key `docstrings:autolens_workspace:scripts/imaging/features/pixelization/delaunay.py:adjacent-docstrings`):
> adjacent docstrings in autolens_workspace/scripts/imaging/features/pixelization/delaunay.py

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

Paths: `scripts/imaging/features/pixelization/delaunay.py`

**Tier rule (Phase 14.1).** `Consequence: glance` is this finding's floor and holds only while the fix stays on its own surface (the file the key names, `scripts/imaging/features/pixelization/delaunay.py` in autolens_workspace: a text, comment or documentation edit). If your diff touches any other file, or changes what the code does, raise `Consequence:` to `judge` before shipping and say why in the PR; never lower it.

Never: release, rehearse, dispatch a release or build workflow, force, or add a quarantine entry. A fix in a repo whose `main` CI is red needs the human's corrective exception to ship (AUTONOMY.md).

<!-- maint-key: docstrings:autolens_workspace:scripts/imaging/features/pixelization/delaunay.py:adjacent-docstrings -->
<!-- filed 2026-11-28 by the maintenance writer (PyAutoBrain#733) -->
