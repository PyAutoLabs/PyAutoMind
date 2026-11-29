# Maintenance: LaTeX eaten by string escapes in autolens_workspace/scripts/interferometer/features/multi_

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
Verified: 2026-11-29 0e66025d (autolens_workspace)
Source-key: escapes:autolens_workspace:scripts/interferometer/features/multi_gaussian_expansion/likelihood_function.py:latex-escapes

**Re-check first.** Filed from the `hygiene:escapes` source (published hygiene ledger, day 2026-11-29, 11.6 h old). Before any work, re-read the hygiene ledger (`batch maintain --dry-run --sources hygiene`): if the key is absent from the latest day and that mode is complete, close this draft as already fixed and stop; if the mode reads partial, check the file by hand before any edit.

Finding (`hygiene:escapes`, key `escapes:autolens_workspace:scripts/interferometer/features/multi_gaussian_expansion/likelihood_function.py:latex-escapes`):
> LaTeX eaten by string escapes in autolens_workspace/scripts/interferometer/features/multi_gaussian_expansion/likelihood_function.py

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

Paths: `scripts/interferometer/features/multi_gaussian_expansion/likelihood_function.py`

**Tier rule (Phase 14.1).** `Consequence: glance` is this finding's floor and holds only while the fix stays on its own surface (the file the key names, `scripts/interferometer/features/multi_gaussian_expansion/likelihood_function.py` in autolens_workspace: a text, comment or documentation edit). If your diff touches any other file, or changes what the code does, or changes any string that is not a docstring or a comment (a plot label, a format string, a regex — any string literal the code uses at runtime: fixing its escapes changes runtime output), raise `Consequence:` to `judge` before shipping and say why in the PR; never lower it.

Never: release, rehearse, dispatch a release or build workflow, force, or add a quarantine entry. A fix in a repo whose `main` CI is red needs the human's corrective exception to ship (AUTONOMY.md).

<!-- maint-key: escapes:autolens_workspace:scripts/interferometer/features/multi_gaussian_expansion/likelihood_function.py:latex-escapes -->
<!-- filed 2026-11-29 by the maintenance writer (PyAutoBrain#733) -->

## Outcome (2026-11-29, shift 2026-11-29-pm)

- Status: complete (merged)
- PR: https://github.com/PyAutoLabs/autolens_workspace/pull/724 (merge d6c4ccdc0b07f6f296ecebb2451da5470bb7e83f, head ef33abf0abc83acaebcef1308d7b68771b57e49b)
- Issue: https://github.com/PyAutoLabs/autolens_workspace/issues/719 (closed)
- Change: seven docstrings in `scripts/interferometer/features/multi_gaussian_expansion/likelihood_function.py` are now `r"""` with single backslashes (the module docstring's `$\chi^2$` was an invalid `\c` escape; six later docstrings had doubled backslashes that showed verbatim in the generated notebook). Parsed AST identical before and after, so runtime output is unchanged; the notebook picks up the single backslashes on its next regeneration.
- Witness (close-out session, on the PR head): Brain's `_hygiene_escapes` detector on the file reads main `warned 1 silent 0` → head `warned 0 silent 0`; `-W error` compile fails on main (`invalid escape sequence '\c'`) and passes on head. The ledger form (key absent from a fresh complete hygiene day) follows on the next hygiene run.
- Gate: witness pass / review CLEAN (docstrings only, AST identical; public-names CLEAN) / Heart green / CI GREEN 8/8.
- Merged by the independent close-out session (claude-opus-5-5) with `--match-head-commit`.
- Revert: `git -C autolens_workspace revert -m 1 d6c4ccdc0b07f6f296ecebb2451da5470bb7e83f`
