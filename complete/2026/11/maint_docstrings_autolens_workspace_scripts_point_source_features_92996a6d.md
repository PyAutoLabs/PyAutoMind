# Maintenance: adjacent docstrings in autolens_workspace/scripts/point_source/features/time_delays.py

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
Source-key: docstrings:autolens_workspace:scripts/point_source/features/time_delays.py:adjacent-docstrings

**Re-check first.** Filed from the `hygiene:docstrings` source (published hygiene ledger, day 2026-11-28, 14.9 h old). Before any work, re-read the hygiene ledger (`batch maintain --dry-run --sources hygiene`): if the key is absent from the latest day and that mode is complete, close this draft as already fixed and stop; if the mode reads partial, check the file by hand before any edit.

Finding (`hygiene:docstrings`, key `docstrings:autolens_workspace:scripts/point_source/features/time_delays.py:adjacent-docstrings`):
> adjacent docstrings in autolens_workspace/scripts/point_source/features/time_delays.py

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

Paths: `scripts/point_source/features/time_delays.py`

**Tier rule (Phase 14.1).** `Consequence: glance` is this finding's floor and holds only while the fix stays on its own surface (the file the key names, `scripts/point_source/features/time_delays.py` in autolens_workspace: a text, comment or documentation edit). If your diff touches any other file, or changes what the code does, raise `Consequence:` to `judge` before shipping and say why in the PR; never lower it.

Never: release, rehearse, dispatch a release or build workflow, force, or add a quarantine entry. A fix in a repo whose `main` CI is red needs the human's corrective exception to ship (AUTONOMY.md).

<!-- maint-key: docstrings:autolens_workspace:scripts/point_source/features/time_delays.py:adjacent-docstrings -->
<!-- filed 2026-11-28 by the maintenance writer (PyAutoBrain#733) -->

## Outcome (2026-11-28, shift 2026-11-28-pm)

- Status: complete (merged)
- PR: https://github.com/PyAutoLabs/autolens_workspace/pull/709 (merge 1dcd598f73d4d757ee0cd47225c4966fe147886c, head 65de10334e8701ea569c6add7922ac527410ac9e)
- Issue: https://github.com/PyAutoLabs/autolens_workspace/issues/708 (closed)
- Change: the one-line "Checkout `autolens_workspace/*/guides/results`" note after `search.fit` in `scripts/point_source/features/time_delays.py` now shares a docstring with the `__Related Geometric Guide__` text that follows it (−2 lines: a closing and an opening `"""`). No wording changed.
- Witness (close-out session, on the PR head): Brain's `_hygiene_docstrings.findings_in_source` on the file reads main 1 finding (313→317) → head 0; a full `_hygiene_docstrings.py --root <task bundle> --json-row` scan is complete (0 parse errors, nothing unscanned) and the time_delays key is absent. The ledger form (key absent from a fresh complete hygiene day) follows on the next hygiene run.
- Gate: witness pass / review CLEAN (diff two docstring delimiters; public-names CLEAN) / Heart green / CI GREEN 8/8.
- Merged by the independent close-out session (claude-opus-5-5) with `--match-head-commit`.
- Revert: `git -C autolens_workspace revert -m 1 1dcd598f73d4d757ee0cd47225c4966fe147886c`
