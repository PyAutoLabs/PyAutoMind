# Two point-source bugs: the all-pairs overflow and the single-image recovery's plane

Shipped 2027-01-01 on the human's "yes make the settings change, open both PRs and merge once green": PyAutoLabs/PyAutoLens#1006. Phase 0A of the `image-count` epic (`draft/feature/autolens/image_count_epic.md`). No issue.

- **Overflow.** `FitPositionsImagePairAll` and its solved-centre version formed `n_model ** n_data` as an integer. From 5 model and 28 observed positions the penalty was wrong, NaN, or gave an infinite log likelihood. Now `n_data * log(n_model)`. Sources with 3 to 5 images were never affected.
- **Wrong plane.** `Result.image_plane_multiple_image_positions` did not pass `plane_redshift` to the recovery that runs when one image is found, so with several source planes the positions could come from the wrong plane.
- **Tests.** Nine new cases fail on the old code. Full suite passed.

- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/1006
