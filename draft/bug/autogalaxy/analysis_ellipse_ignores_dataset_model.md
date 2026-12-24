# AnalysisEllipse silently ignores a dataset_model

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: an ellipse fit with a known grid offset recovers it, or a dataset_model raises a clear error; fits without one are bit-identical.
Review-minutes: 5
Unattended: ready
Lane: any
Filed: 2026-12-24

A model with a `dataset_model` gives exactly the same `AnalysisEllipse` likelihood as one without it, with no warning. Measured 2026-12-24 with an offset of (0.5, -0.3) and a 30 degree rotation.

Ellipse fits use imaging data, where `AnalysisImaging` does apply the transform, so applying it here is the natural fix. PyAutoGalaxy#921 did this for interferometer fits. Raising an error is the alternative.

Source: cloud Growth run, 2026-12-24 (12 bugs); filed at the human's request.
