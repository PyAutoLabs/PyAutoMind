## interferometer-dataset-model
- completed: 2026-12-24
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/921 (merged f173beb730)
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/981 (merged 1c65ff869f)
- approved: cloud Growth run of 12 bugs, launched by the human 2026-12-24; merged on the human's message "merge the green PRs in the right order"
- review: by the orchestrating session, not a separate review agent; CI green. Before merging, the 15 PRs of the run were merged together and all four library suites run: PyAutoArray, PyAutoGalaxy (3791) and PyAutoLens (1657) passed with no failure; PyAutoFit had only the 18 failures main has in that container. The merged mains equal the tested trees.
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/921
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/981
- summary: AnalysisInterferometer applies the grid offset, rotation and linear map of the model's dataset_model, as AnalysisImaging does. **Past interferometer fits with a non-default transform are wrong**, and their output folder name should not change, so delete or rename them. Release note needed. New error: shared_preloads=True with different transforms per channel raises. Follow-ups filed: analysis_ellipse_ignores_dataset_model, weak_and_point_analyses_ignore_dataset_model, critical_curve_overlay_ignores_dataset_model.

## Original prompt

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
