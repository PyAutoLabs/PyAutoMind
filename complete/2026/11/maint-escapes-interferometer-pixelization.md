Merged autolens_workspace#726 on 2026-11-30 (human `/prm`), closing autolens_workspace#721. It ran in maintenance shift 2026-11-29-pm as a generated `glance` task. The close-out was never reached in that shift, so it waited for the human's `/prm`.

The docstrings in `scripts/interferometer/features/pixelization/likelihood_function.py` are now raw strings (`r"""`). Their LaTeX is no longer eaten by string escapes.

Evidence:
- **Tests:** none apply (a docstring-only workspace edit). `py_compile` OK.
- **Scanner:** `_hygiene_escapes` on the file read warned 1, silent 1 on main and warned 0, silent 0 on the branch.
- **Smoke:** targeted import check of `imaging/modeling.py` PASS.
- **Review:** an independent Opus 5.5 review was CLEAN. Heart was GREEN at the door.
- **CI:** GREEN, 8/8 checks, mergeable clean, at `62e19445`. Merged as `58bba19e9`.

Still open:
- **Witness:** the key is absent from a fresh hygiene ledger day whose mode is complete. This closes on the next published ledger day.

## Original prompt

# Maintenance: LaTeX eaten by string escapes in autolens_workspace/scripts/interferometer/features/pixeli

Type: maintenance
Target: autolens_workspace
Repos:
- autolens_workspace
Difficulty: large
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-11-29
Consequence: glance
Witness: the key is absent from a fresh hygiene ledger day whose mode is complete
Review-minutes: 2
Lane: local-dev
Unattended: ready
Issued: 2026-11-29
Verified: 2026-11-29 0e66025d (autolens_workspace)
Source-key: escapes:autolens_workspace:scripts/interferometer/features/pixelization/likelihood_function.py:latex-escapes

**Re-check first.** Filed from the `hygiene:escapes` source (published hygiene ledger, day 2026-11-29, 11.6 h old). Before any work, re-read the hygiene ledger (`batch maintain --dry-run --sources hygiene`): if the key is absent from the latest day and that mode is complete, close this draft as already fixed and stop; if the mode reads partial, check the file by hand before any edit.

Finding (`hygiene:escapes`, key `escapes:autolens_workspace:scripts/interferometer/features/pixelization/likelihood_function.py:latex-escapes`):
> LaTeX eaten by string escapes in autolens_workspace/scripts/interferometer/features/pixelization/likelihood_function.py

**Action.** Fix the LaTeX the string escapes eat in this file. For a docstring, make it raw (`r"""`), never double its backslashes: the notebook converter copies docstring source verbatim, so doubled backslashes show up in the generated notebook. Double backslashes only in a string that is not a docstring. Glance only while every changed string is a docstring or a comment; changing any other string literal (a plot label, a format string, a regex) changes runtime output and raises the tier to judge.

Evidence:
```json
{
 "action": "fix the LaTeX the string escapes eat in this file. For a docstring, make it raw (`r\"\"\"`), never double its backslashes: the notebook converter copies docstring source verbatim, so doubled backslashes show up in the generated notebook. Double backslashes only in a string that is not a docstring. Glance only while every changed string is a docstring or a comment; changing any other string literal (a plot label, a format string, a regex) changes runtime output and raises the tier to judge",
 "date": "2026-11-29",
 "mode": "escapes",
 "mode_count": 5,
 "mode_status": "finding",
 "reference": "latex-escapes",
 "sha": "5f5bd9c7f008c315d2851d8e301814ca07d9101f"
}
```

Paths: `scripts/interferometer/features/pixelization/likelihood_function.py`

**Tier rule (Phase 14.1).** `Consequence: glance` is this finding's floor and holds only while the fix stays on its own surface (the file the key names, `scripts/interferometer/features/pixelization/likelihood_function.py` in autolens_workspace: a text, comment or documentation edit). If your diff touches any other file, or changes what the code does, or changes any string that is not a docstring or a comment (a plot label, a format string, a regex — any string literal the code uses at runtime: fixing its escapes changes runtime output), raise `Consequence:` to `judge` before shipping and say why in the PR; never lower it.

Never: release, rehearse, dispatch a release or build workflow, force, or add a quarantine entry. A fix in a repo whose `main` CI is red needs the human's corrective exception to ship (AUTONOMY.md).

<!-- maint-key: escapes:autolens_workspace:scripts/interferometer/features/pixelization/likelihood_function.py:latex-escapes -->
<!-- filed 2026-11-29 by the maintenance writer (PyAutoBrain#733) -->
