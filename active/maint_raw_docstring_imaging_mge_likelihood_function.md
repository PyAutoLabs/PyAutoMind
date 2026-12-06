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
