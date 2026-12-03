# Maintenance: LaTeX eaten by string escapes in autogalaxy_workspace/scripts/interferometer/features/mult

Type: maintenance
Target: autogalaxy_workspace
Repos:
- autogalaxy_workspace
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-12-03
Consequence: glance
Witness: the key is absent from a fresh hygiene ledger day whose mode is complete
Review-minutes: 2
Lane: local-dev
Unattended: ready
Issued: 2026-12-03
Verified: 2026-12-03 1149ed59 (autogalaxy_workspace)
Source-key: escapes:autogalaxy_workspace:scripts/interferometer/features/multi_gaussian_expansion/likelihood_function.py:latex-escapes

**Re-check first.** Filed from the `hygiene:escapes` source (published hygiene ledger, day 2026-12-03, 13.0 h old). Before any work, re-read the hygiene ledger (`batch maintain --dry-run --sources hygiene`): if the key is absent from the latest day and that mode is complete, close this draft as already fixed and stop; if the mode reads partial, check the file by hand before any edit.

Finding (`hygiene:escapes`, key `escapes:autogalaxy_workspace:scripts/interferometer/features/multi_gaussian_expansion/likelihood_function.py:latex-escapes`):
> LaTeX eaten by string escapes in autogalaxy_workspace/scripts/interferometer/features/multi_gaussian_expansion/likelihood_function.py

**Action.** Fix the LaTeX the string escapes eat in this file. For a docstring, make it raw (`r"""`), never double its backslashes: the notebook converter copies docstring source verbatim, so doubled backslashes show up in the generated notebook. Double backslashes only in a string that is not a docstring. Glance only while every changed string is a docstring or a comment; changing any other string literal (a plot label, a format string, a regex) changes runtime output and raises the tier to judge.

Evidence:
```json
{
 "action": "fix the LaTeX the string escapes eat in this file. For a docstring, make it raw (`r\"\"\"`), never double its backslashes: the notebook converter copies docstring source verbatim, so doubled backslashes show up in the generated notebook. Double backslashes only in a string that is not a docstring. Glance only while every changed string is a docstring or a comment; changing any other string literal (a plot label, a format string, a regex) changes runtime output and raises the tier to judge",
 "date": "2026-12-03",
 "mode": "escapes",
 "mode_count": 1,
 "mode_status": "finding",
 "reference": "latex-escapes",
 "sha": "3057d823412ea048aa2108f1d8f28df7be69aa66"
}
```

Paths: `scripts/interferometer/features/multi_gaussian_expansion/likelihood_function.py`

**Tier rule (Phase 14.1).** `Consequence: glance` is this finding's floor and holds only while the fix stays on its own surface (the file the key names, `scripts/interferometer/features/multi_gaussian_expansion/likelihood_function.py` in autogalaxy_workspace: a text, comment or documentation edit). If your diff touches any other file, or changes what the code does, or changes any string that is not a docstring or a comment (a plot label, a format string, a regex — any string literal the code uses at runtime: fixing its escapes changes runtime output), raise `Consequence:` to `judge` before shipping and say why in the PR; never lower it.

Never: release, rehearse, dispatch a release or build workflow, force, or add a quarantine entry. A fix in a repo whose `main` CI is red needs the human's corrective exception to ship (AUTONOMY.md).

<!-- maint-key: escapes:autogalaxy_workspace:scripts/interferometer/features/multi_gaussian_expansion/likelihood_function.py:latex-escapes -->
<!-- filed 2026-12-03 by the maintenance writer (PyAutoBrain#733) -->
