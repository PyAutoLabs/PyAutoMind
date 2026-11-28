# Maintenance: LaTeX eaten by string escapes in autolens_workspace/scripts/imaging/features/multi_gaussia

Type: maintenance
Target: autolens_workspace
Repos:
- autolens_workspace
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
Verified: 2026-11-28 929992ef (autolens_workspace)
Source-key: escapes:autolens_workspace:scripts/imaging/features/multi_gaussian_expansion/likelihood_function.py:latex-escapes

**Re-check first.** Filed from the `hygiene:escapes` source (published hygiene ledger, day 2026-11-28, 20.3 h old). Before any work, re-read the hygiene ledger (`batch maintain --dry-run --sources hygiene`): if the key is absent from the latest day and that mode is complete, close this draft as already fixed and stop; if the mode reads partial, check the file by hand before any edit.

Finding (`hygiene:escapes`, key `escapes:autolens_workspace:scripts/imaging/features/multi_gaussian_expansion/likelihood_function.py:latex-escapes`):
> LaTeX eaten by string escapes in autolens_workspace/scripts/imaging/features/multi_gaussian_expansion/likelihood_function.py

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

Paths: `scripts/imaging/features/multi_gaussian_expansion/likelihood_function.py`

**Tier rule (Phase 14.1).** `Consequence: glance` is this finding's floor and holds only while the fix stays on its own surface (the file the key names, `scripts/imaging/features/multi_gaussian_expansion/likelihood_function.py` in autolens_workspace: a text, comment or documentation edit). If your diff touches any other file, or changes what the code does, or changes any string that is not a docstring or a comment (a plot label, a format string, a regex — any string literal the code uses at runtime: fixing its escapes changes runtime output), raise `Consequence:` to `judge` before shipping and say why in the PR; never lower it.

Never: release, rehearse, dispatch a release or build workflow, force, or add a quarantine entry. A fix in a repo whose `main` CI is red needs the human's corrective exception to ship (AUTONOMY.md).

<!-- maint-key: escapes:autolens_workspace:scripts/imaging/features/multi_gaussian_expansion/likelihood_function.py:latex-escapes -->
<!-- filed 2026-11-28 by the maintenance writer (PyAutoBrain#733) -->

## Outcome (2026-11-28, shift 2026-11-28-pm2)

- Status: complete (merged)
- PR: https://github.com/PyAutoLabs/autolens_workspace/pull/714 (merge a074c29c6e79193fa99ac8808bd8dacc7fcb8e87, head 2fd761840dd253b9abda171ddcb70fea33be76bc)
- Issue: https://github.com/PyAutoLabs/autolens_workspace/issues/711 (closed)
- Change: line 35 of the module docstring of `scripts/imaging/features/multi_gaussian_expansion/likelihood_function.py` now reads `$\\chi^2$` (it read `$\chi^2$`, where `\c` is an invalid escape). The Python string value is unchanged.
- Witness (close-out session, on the PR head): Brain's `_hygiene_escapes` detector on the file reads main `warned 1 silent 0` → head `warned 0 silent 0`. The ledger form (key absent from a fresh complete hygiene day) follows on the next hygiene run.
- Gate: witness pass / review CLEAN at merge (one docstring line; public-names CLEAN) / Heart green / CI GREEN 8/8.
- Merged by the independent close-out session (claude-opus-5-5) with `--match-head-commit`.
- **Post-merge finding (close-out session):** the notebook converter copies docstring source text verbatim, so the next notebook regeneration puts `$\\chi^2$` into the notebook markdown, which MathJax renders as a line break followed by "chi". The review should have caught this before the merge. Sibling #715 used `r"""`, which keeps the notebook intact. Follow-up: `draft/maintenance/autolens_workspace/maint_raw_docstring_imaging_mge_likelihood_function.md`. The human should judge whether the glance shadow row stays `merged-unchanged`.
- Revert: `git -C autolens_workspace revert -m 1 a074c29c6e79193fa99ac8808bd8dacc7fcb8e87`
