# `AnalysisInterferometer` ignores the `dataset_model` of the model

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
- PyAutoLens
Themes:
- multi-band
- interferometer
Difficulty: small
Autonomy: supervised
Priority: normal
Consequence: judge
Status: formalised
Filed: 2026-12-22

Found 2026-12-22 while testing PyAutoGalaxy#900.

`FitInterferometer` takes a `dataset_model` and applies its offset, rotation and linear map to the grids and
the mesh. `AnalysisInterferometer.fit_from`, in PyAutoGalaxy and PyAutoLens, never passes one: a model with a
`dataset_model` for an interferometer dataset is fitted as if it had none, and free offset or rotation parameters have
no effect on the likelihood. Nothing warns the user.

The aggregator's `_fit_interferometer_from` does pass the `dataset_model`, so the reloaded fit differs from the fit the
search made.

Decide one of:

- pass the `dataset_model` through `fit_from` (as `AnalysisImaging` does), which makes interferometer offsets usable in
  multi-dataset fits, and check the `preloads` and datacube shared-state paths which assume one mesh; or
- raise when the model holds a `dataset_model` which is not the default.

Tests: a live interferometer fit with an offset equals the same `FitInterferometer` made directly, and equals its reload.
