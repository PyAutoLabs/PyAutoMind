# The point-source examples keep observed images down to magnification 0.1 again

Shipped 2027-01-01 on the human's "yes make the settings change, open both PRs and merge once green": PyAutoLabs/autolens_workspace#781 and PyAutoLabs/autolens_profiling#608. Phase 0B part 1 of the `image-count` epic. No issue.

- **Why.** autolens_workspace#779 raised the solver's magnification threshold to 0.5. It then deletes any observed image fainter than that, and the fit rejects the correct lens model (6.9 to -1717 in log likelihood for one double).
- **Change.** Threshold 0.5 to 0.1 in 13 examples, their notebooks and four profiling scripts; precision stays 1e-5; pinned log likelihoods unchanged.
- **Not done.** The 0.07" starting grid, approved at "about three times" the time, costs five to six times on a full likelihood and was not applied. Ruling R1 then chose the certified solver: `draft/feature/autolens/certified_solver_mass_field_shear.md`.

Phase 0A, the two bug fixes, is `complete/2027/01/image-count-p0a-point-source-bugs.md`.

## Original prompt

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
2. A solver that finds the faint image of a lopsided double: R1 ruled 2027-01-01, its own prompt is `draft/feature/autolens/certified_solver_mass_field_shear.md`.
