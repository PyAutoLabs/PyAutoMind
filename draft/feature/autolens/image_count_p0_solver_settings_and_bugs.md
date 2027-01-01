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

## 0A — PyAutoLens — MERGED 2027-01-01, PyAutoLens#1006

1. `FitPositionsImagePairAll.chi_squared` forms `n_model ** n_data` as an integer before taking its log. From 5 model and 28 observed positions it overflows: a wrong penalty, NaN, or an infinite log likelihood. Use `n_data * log(n_model)`.
2. `Result.image_plane_multiple_image_positions` does not pass `plane_redshift` to the single-image recovery, so a double source plane recovers images for the wrong plane.

## 0B — autolens_workspace and autolens_profiling (needs ruling R1)

1. Threshold 0.5 back to 0.1 in the 13 examples of autolens_workspace#779 and the scripts of autolens_profiling#604, keeping precision 1e-5: MERGED 2027-01-01, autolens_workspace#781 and autolens_profiling#608. The pinned log likelihoods do not change.
2. Still to do, after R1: a solver or grid that finds the faint image of a lopsided double in those examples. The options and their cost are in the ledger. Then the notebooks, the pins if they move, new timings, and a check that every example still returns the observed number of images.
