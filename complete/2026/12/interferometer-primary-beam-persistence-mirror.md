- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/945
Interferometer primary-beam persistence mirrored in PyAutoLens (deferred step 4 of
PyAutoGalaxy#654, merged as #655).

PyAutoLens reuses autogalaxy's `interferometer_hdu_list_from` / `_interferometer_from`, so the
`PRIMARY_BEAM` HDU was already written and reloaded; no source change.
- `autolens/interferometer/model/analysis.py`: `save_attributes` docstring names the trailing
  `PRIMARY_BEAM` HDU.
- New test `test__save_attributes__array_free_beamed_dataset__aggregator_round_trip` (HDU layout,
  `primary_beam_slim` reload on dataset and sparse operator, tracer fit `log_evidence` /
  `figure_of_merit` at rel 1e-10, both differing from the beamless fit).

Verification: `test_analysis_interferometer.py` 16 passed; targeted smoke 9/9. CI green. Merged by the
human's /prm, 2026-12-18.

- issue: https://github.com/PyAutoLabs/PyAutoLens/issues/944
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/945

## Original prompt

# PyAutoLens mirror of the interferometer primary-beam persistence (docstring + round-trip test)

Type: feature
Target: PyAutoLens
Repos:
- PyAutoLens
Difficulty: small
Autonomy: safe
Priority: low
Parent: complete/2026/10/interferometer-primary-beam-persistence.md
Status: formalised
Consequence: notify
Witness: a beamed array-free save_attributes → aggregator round trip in test_autolens/interferometer/model/test_analysis_interferometer.py reproduces primary_beam_slim and the fit figure_of_merit
Review-minutes: 1
Unattended: ready
Verified: 2026-12-18 d393d93e (PyAutoLens)
Lane: any
Filed: 2026-10-21
Unblocked: 2026-10-21 — PyAutoLens claim released (complete/2026/10/point-dataset-positions-panel.md)

## What

Deferred step 4 of PyAutoGalaxy#654 (merged as #655). PyAutoLens reuses `ag`'s `interferometer_hdu_list_from` and `_interferometer_from`, so no source change: add one line to the `save_attributes` docstring at `autolens/interferometer/model/analysis.py:336-339` ("The primary beam, as a trailing PRIMARY_BEAM HDU, when the dataset carries one") and a beamed round-trip test mirroring `test_autolens/interferometer/model/test_analysis_interferometer.py:220` using `aa.primary_beam_gaussian_from` on the `interferometer_7` mask.
