- completed: 2027-01-02
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1925
- workspace-pr: https://github.com/PyAutoLabs/autofit_workspace/pull/191
- workspace-pr: https://github.com/PyAutoLabs/autolens_workspace/pull/783
- workspace-pr: https://github.com/PyAutoLabs/autogalaxy_workspace/pull/304
- workspace-pr: https://github.com/PyAutoLabs/autolens_assistant/pull/220
- workspace-pr: https://github.com/PyAutoLabs/autogalaxy_assistant/pull/56
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1925

Built by cloud shift 2027-01-01-pm, no issue. Reviewed by a separate agent. Merged on the human's command ("Yes to all fix and prm").

The default is 30 walks; the lens and galaxy scripts and assistants set `walks=5`. **For users:** a fit which does not set `walks` gets a new output folder and starts again. On one 6-parameter example, six seeds on each of two datasets, 5 steps gave a log evidence about 8 to 9 below 30 steps on average.

## Original prompt

# Dynesty takes 30 walk steps by default, and lensing keeps 5

Type: feature
Target: autofit
Repos:
- PyAutoFit
- autofit_workspace
- autogalaxy_workspace
- autolens_workspace
Themes:
- samplers
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: `af.DynestyStatic()` and `af.DynestyDynamic()` have `walks == 30`; every galaxy and lens script that uses Dynesty passes `walks=5` and has the same search identifier as before; `docs/cookbooks/search.md` and the autofit_workspace scripts show the values of the code.
Review-minutes: 6
Unattended: ready
Lane: any
Filed: 2026-12-29

## Decided by the human, 2026-12-30

"5 works for lensing but 30 should be default elsewhere."

So PyAutoFit's default for `walks` goes from 5 to 30, and lensing fits keep 5.

## What to do

1. Change the default in `autofit/non_linear/search/nest/dynesty/search/abstract.py`, and the pinned identifiers in `test_autofit/database/identifier/test_identifiers.py`.
2. Pass `walks=5` wherever lensing or galaxy fits use Dynesty. PyAutoGalaxy, PyAutoLens and PyAutoCTI do not build a Dynesty search themselves, so this is about scripts. Start with `scripts/guides/modeling/searches.py` in autolens_workspace and autogalaxy_workspace, and search for others.
3. Correct `docs/cookbooks/search.md`, which shows `walks=25, facc=0.5` where the code has 5 and 0.2, and check `scripts/searches/nest.py` and `scripts/cookbooks/search.py` in autofit_workspace. `facc` was not part of the decision, so it stays at 0.2.

**PyAutoFit#1917 changes the same files,** so start after it is merged. It merged on 2026-12-30.

## What it does to existing fits

`walks` is part of the search identifier.

- A fit which passes `walks=5` keeps its identifier and resumes.
- An unfinished fit on the default starts again in a new folder. **This includes a user's own lensing script that does not pass `walks`:** it would also move to 30. Say both in the release notes.

## Evidence

dynesty's own rule for a random walk is 20 plus the number of free parameters. On the blended three Gaussians (10 parameters):

| DynestyStatic | Accepted | Mean ln Z error | Scatter | Evaluations, median |
|---|---:|---:|---:|---:|
| 200 live points, 5 steps | 3 of 15 | -3.3 nat | 4.9 nat | 64 thousand |
| 400 live points, 30 steps | 10 of 15 | +0.1 nat | 1.1 nat | 705 thousand |

The test changed both values, so how much comes from the steps alone is not known. A default fit will also need several times more evaluations.

Source: cloud Adaptation shift, 2026-12-29 (PyAutoLabs/autofit_inference#29). Note: `wiki/research/adaptation_dynesty_settings_blend.md`.
