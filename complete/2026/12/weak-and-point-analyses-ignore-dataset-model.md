- completed: 2026-12-25
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/984 (merged c06f11430d)
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/984
- approved: merged on the human's message in chat, "yes prm on all"
- shift: cloud Growth run, https://github.com/PyAutoLabs/PyAutoMind/issues/665
- summary: `AnalysisWeak` and `AnalysisPoint` raise when the model has a `dataset_model`, which they ignored. A fit that is already complete still loads, with a warning.
- witness: met.

## Original prompt

# Weak lensing and point source fits silently ignore a dataset_model

Type: bug
Target: PyAutoLens
Repos:
- PyAutoLens
Themes:
- point-source
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: AnalysisWeak and AnalysisPoint raise a clear error for a model with a dataset_model (or apply it); models without one are unchanged.
Review-minutes: 5
Unattended: ready
Lane: any
Filed: 2026-12-24

A model with a `dataset_model` (an offset, rotation or linear map of the grid) gives exactly the same likelihood as one without it in `AnalysisWeak` and `AnalysisPoint`. Nothing warns the user, and a free offset is an unconstrained parameter. Measured 2026-12-24 with an offset of (0.5, -0.3) and a 30 degree rotation.

Decision to make: raise an error, or apply the transform. Raising is the smaller change and stops the silent failure.

PyAutoGalaxy#921 and PyAutoLens#981 fixed the same fault for interferometer fits by applying it. The ellipse analysis has its own prompt, `draft/bug/autogalaxy/analysis_ellipse_ignores_dataset_model.md`.

Source: cloud Growth run, 2026-12-24 (12 bugs); filed at the human's request.
