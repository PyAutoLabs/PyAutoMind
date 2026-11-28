## Outcome (2026-11-28, shift 2026-11-28-pm2, merged by human /prm)

- Status: complete (merged)
- PR: https://github.com/PyAutoLabs/autolens_workspace/pull/718 (merge e5a5ac6c2f7b1779923290f654b9b5386ea210a4, head 4078b7f5d0)
- Issue: https://github.com/PyAutoLabs/autolens_workspace/issues/706 (closed)
- Change: in `scripts/point_source/features/fluxes.py` the trailing results-pointer docstring and the `__Related Geometric Guide__` docstring are merged into one block (2 lines deleted, prose unchanged), matching the `time_delays.py` sibling.
- History: parked in shift 2026-11-28-pm on Q46 (autolens_workspace held by cluster-solver-grid-default); the human answered "share the repo"; the worker guard ignored the override (fixed in PyAutoBrain#752); resumed in 2026-11-28-pm2.
- Witness (pre-merge proxy, worker): AST scan of adjacent docstrings main 1 → head 0, file parses. The ledger form follows on the next hygiene run.
- Gate: tests n/a (workspace) / smoke import check imaging/modeling.py PASS / review independent CLEAN / Heart STALE, acknowledged in the brief / CI GREEN 8/8.
- Not merged unattended: the shift's merge-cap 3 was reached; merged by the human's /prm, unchanged (one worker commit).
- Revert: `git -C autolens_workspace revert -m 1 e5a5ac6c2f7b1779923290f654b9b5386ea210a4`

## Original prompt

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
