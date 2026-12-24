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
