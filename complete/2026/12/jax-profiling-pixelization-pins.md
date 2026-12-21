## jax-profiling-pixelization-pins
- issue: https://github.com/PyAutoLabs/autolens_workspace_developer/issues/150
- completed: 2026-12-21
- workspace-pr: https://github.com/PyAutoLabs/autolens_workspace_developer/pull/151 (merged a78eb16603)
- approved: shift brief 2026-12-21-pm; merged by human /prm ("Merge all three") 2026-12-21, with the no-checks rule waived by the human: autolens_workspace_developer has no CI workflows
- heart: Heart RED (release validation FAILED, stage integrate) acknowledged at launch
- summary: jax_profiling pixelization scripts hit an OrientationException and then a stale adaptive-mesh pin after PyAutoArray#756; the scripts and pins are updated on the branch. No CI exists in this repo, so the evidence is the worker's own script runs recorded on the PR.

## Original prompt

# jax_profiling pixelization scripts: OrientationException, then a stale adaptive-mesh pin

Type: bug
Target: autolens_workspace_developer
Repos:
- autolens_workspace_developer
Difficulty: small
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-12-21
Consequence: judge
Verified: 2026-12-21 b4ceb1c4 (autolens_workspace_developer)

## Finding

`jax_profiling/jit/imaging/pixelization.py` and `jax_profiling/gradient/imaging/pixelization.py` use RectangularBilinearAdaptDensity and assert the HST log evidence with `assert_allclose` rtol 1e-4.

On main they fail before any likelihood is computed. An `OrientationException` comes from the north-up switch: the committed (or stale) `jax_profiling/dataset/imaging/hst` file has no WCS or PYROWS card.

Once that is fixed, the pin will most likely also be stale. PyAutoArray#756 (adaptive rectangular meshes zero the true guard ring) shifted every adaptive-mesh likelihood; see autolens_workspace_test#398.

## What to do

Regenerate or convert the HST dataset for north-up. Then re-run both scripts and re-pin the evidence to main, citing #756.

Found while diagnosing the red workspace sweep (PyAutoHeart run 50778088927), 2026-12-21.
