# Image-count phase 0: stop the solver settings losing observed images, and fix two point-source bugs

Type: bug
Target: autolens
Repos:
- PyAutoLens
- autolens_workspace
- autolens_profiling
Themes:
- point-source
Difficulty: medium
Autonomy: supervised
Priority: high
Status: formalised
Consequence: judge
Witness: the two regression tests fail on the old code and pass on the new; with the new example settings at most 1 % of 300 single-galaxy doubles lose a fainter image of magnification above 0.15 (62 of 165 in the range 0.15 to 0.5 today); the examples run under the smoke profile
Review-minutes: 15
Unattended: never
Lane: any
Epic: image-count
Phase: 0
Parent: draft/feature/autolens/image_count_epic.md
Filed: 2027-01-01

Evidence: `image_count_epic_surveys/00_review.md`, findings 1 and 2 and the bug table.

## 0A — PyAutoLens (approved in chat 2027-01-01)

1. `FitPositionsImagePairAll.chi_squared` forms `n_model ** n_data` as an integer before taking its log. From 5 model and 28 observed positions it overflows: a wrong penalty, NaN, or an infinite log likelihood. Use `n_data * log(n_model)`.
2. `Result.image_plane_multiple_image_positions` does not pass `plane_redshift` to the single-image recovery, so a double source plane recovers images for the wrong plane.

## 0B — autolens_workspace and autolens_profiling (needs ruling R1)

1. Threshold 0.5 back to 0.1 in the 13 examples of autolens_workspace#779 and the scripts of autolens_profiling#604, and a 0.07″ starting grid (size kept at 20″). Keep precision 1e-5.
2. Restore the text on the central image, and say what to do when an observed image is fainter than the threshold.
3. Notebooks for the changed cells; re-pin the profiling log likelihoods against the certified solver and re-time.
4. Check the lensed-quasar and multi-galaxy examples still return the observed number of images, and measure the grid's cost in a batch.
