# Maintenance: LaTeX eaten by string escapes in autogalaxy_workspace/scripts/interferometer/features/line

Type: maintenance
Target: autogalaxy_workspace
Repos:
- autogalaxy_workspace
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-11-28
Consequence: glance
Witness: the key is absent from a fresh hygiene ledger day whose mode is complete
Review-minutes: 3
Lane: local-dev
Unattended: ready
Verified: 2026-11-28 0958ae96 (autogalaxy_workspace)
Source-key: escapes:autogalaxy_workspace:scripts/interferometer/features/linear_light_profiles/likelihood_function.py:latex-escapes

**Re-check first.** Filed from the `hygiene:escapes` source (published hygiene ledger, day 2026-11-28, 14.9 h old). Before any work, re-read the hygiene ledger (`batch maintain --dry-run --sources hygiene`): if the key is absent from the latest day and that mode is complete, close this draft as already fixed and stop; if the mode reads partial, check the file by hand before any edit.

Finding (`hygiene:escapes`, key `escapes:autogalaxy_workspace:scripts/interferometer/features/linear_light_profiles/likelihood_function.py:latex-escapes`):
> LaTeX eaten by string escapes in autogalaxy_workspace/scripts/interferometer/features/linear_light_profiles/likelihood_function.py

**Action.** Fix the LaTeX the string escapes eat in this file (a raw string or doubled backslashes). Glance only while every changed string is a docstring or a comment; changing any other string literal (a plot label, a format string, a regex) changes runtime output and raises the tier to judge.

Evidence:
```json
{
 "action": "fix the LaTeX the string escapes eat in this file (a raw string or doubled backslashes). Glance only while every changed string is a docstring or a comment; changing any other string literal (a plot label, a format string, a regex) changes runtime output and raises the tier to judge",
 "date": "2026-11-28",
 "mode": "escapes",
 "mode_count": 10,
 "mode_status": "finding",
 "reference": "latex-escapes",
 "sha": "3534eb935f84b0f64f4794d66a95b7faaedfb8f1"
}
```

Paths: `scripts/interferometer/features/linear_light_profiles/likelihood_function.py`

**Tier rule (Phase 14.1).** `Consequence: glance` is this finding's floor and holds only while the fix stays on its own surface (the file the key names, `scripts/interferometer/features/linear_light_profiles/likelihood_function.py` in autogalaxy_workspace: a text, comment or documentation edit). If your diff touches any other file, or changes what the code does, or changes any string that is not a docstring or a comment (a plot label, a format string, a regex — any string literal the code uses at runtime: fixing its escapes changes runtime output), raise `Consequence:` to `judge` before shipping and say why in the PR; never lower it.

Never: release, rehearse, dispatch a release or build workflow, force, or add a quarantine entry. A fix in a repo whose `main` CI is red needs the human's corrective exception to ship (AUTONOMY.md).

<!-- maint-key: escapes:autogalaxy_workspace:scripts/interferometer/features/linear_light_profiles/likelihood_function.py:latex-escapes -->
<!-- filed 2026-11-28 by the maintenance writer (PyAutoBrain#733) -->

## Outcome (2026-11-28, shift 2026-11-28-pm)

- Status: complete (merged)
- PR: https://github.com/PyAutoLabs/autogalaxy_workspace/pull/288 (merge 96f48eba7739c4d86ea3e32dfb311dc4a4286932, head 169a09c1bf0e41225b78b036fe47a2dc5c3cb271)
- Issue: https://github.com/PyAutoLabs/autogalaxy_workspace/issues/287 (closed)
- Change: the two `$\chi^2$` lines (34, 57) in the module docstring of `scripts/interferometer/features/linear_light_profiles/likelihood_function.py` now write `$\\chi^2$`. Docstring only; runtime output unchanged.
- Witness (close-out session, on the PR head): Brain's `_hygiene_escapes` detector on the file reads main `warned 1 silent 0` → head `warned 0 silent 0`; `python3 -W error` compile is clean. The ledger form (key absent from a fresh complete hygiene day) follows on the next hygiene run.
- Gate: witness pass / review CLEAN (diff two docstring lines; public-names CLEAN) / Heart green / CI GREEN 8/8.
- Merged by the independent close-out session (claude-opus-5-5) with `--match-head-commit`.
- Revert: `git -C autogalaxy_workspace revert -m 1 96f48eba7739c4d86ea3e32dfb311dc4a4286932`
