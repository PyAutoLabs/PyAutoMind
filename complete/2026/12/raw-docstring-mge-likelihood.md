# Maintenance: make the imaging MGE likelihood_function docstring raw instead of doubled backslash

Completed: 2026-12-06
Issue: https://github.com/PyAutoLabs/autolens_workspace/issues/731
PR: https://github.com/PyAutoLabs/autolens_workspace/pull/733 (merged 505bb1c, 2026-12-06, unattended close-out of shift 2026-12-06-pm)
Consequence: glance

## What shipped

`scripts/imaging/features/multi_gaussian_expansion/likelihood_function.py`: the module
docstring now opens with `r"""` and line 35 reads `$\chi^2$` (one backslash), reverting
the `$\\chi^2$` written by autolens_workspace#714. The Python value of the docstring is
unchanged; the next notebook regeneration renders `\chi` instead of a MathJax line break,
as for the sibling fix autolens_workspace#715. The committed notebook keeps the old text
until that regeneration.

## Close-out gate (independent session, claude-opus-5-5)

- Witness re-run on head 58b2357d: line 1 `r"""`, line 35 `$\chi^2$`, Brain
  `_hygiene_escapes` warned 0, silent 0; the docstring holds exactly one backslash.
- Review: 2-line docstring diff, no behaviour change; the #715 sibling's `r"""` docstring
  converts to a clean markdown cell with single-backslash `\chi^2`.
- public-names CLEAN (not a library repo); docs-scope: not a docs: task.
- Heart dev-ship verdict (autolens_workspace): green.
- CI: ci-verdict GREEN 8/8, mergeable clean; merged with --match-head-commit.

## Original prompt

# Maintenance: make the imaging MGE likelihood_function docstring raw instead of doubled backslash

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
Witness: `scripts/imaging/features/multi_gaussian_expansion/likelihood_function.py` opens its module docstring with `r"""`, line 35 reads `$\chi^2$` with one backslash, and Brain's `_hygiene_escapes` detector reads warned 0, silent 0 on the file
Review-minutes: 3
Issued: 2026-12-06
Verified: 2026-12-06 dfe98cdf (autolens_workspace)
Lane: local-dev

Follow-up to `complete/2026/11/maint_escapes_autolens_workspace_scripts_imaging_features_multi_ga.md` (autolens_workspace#714, merged 2026-11-28).

#714 fixed the invalid `\c` escape by writing `$\\chi^2$` in the module docstring. That silences Python, but the notebook converter (`ipynb-py-convert`, PyAutoHands `build_util.py py_to_notebook`) copies docstring source text into notebook markdown verbatim. The next notebook regeneration would therefore put `$\\chi^2$` into the markdown, and MathJax reads `\\` as a line break followed by "chi".

**Action.** Revert the doubled backslash on line 35 to `$\chi^2$` and make the module docstring raw (`r"""`), as the sibling fix autolens_workspace#715 did for `linear_light_profiles/likelihood_function.py`. Docstring only. Check that no other backslash in that docstring relies on escape processing (none should: it is LaTeX prose). Then the Python value and the notebook markdown both stay `\chi`.

Paths: `scripts/imaging/features/multi_gaussian_expansion/likelihood_function.py`
