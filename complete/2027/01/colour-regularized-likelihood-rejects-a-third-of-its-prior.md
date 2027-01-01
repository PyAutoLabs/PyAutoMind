# The colour-regularized joint likelihood raised for about a third of its prior

Shipped 2027-01-01 on the human's "Yes and prm": PyAutoLabs/PyAutoArray#814. Heart was RED; the same answer approved the development and the merge. Every required GitHub check was green.

- **Cause:** the joint solver always took the first band as its base. Where the second is regularized far more strongly, its rounding errors exceed what the first says about the value the bands share. The bands now enter in the order which loses least at the worst pixel.
- **Exceptions:** 47 of 256 prior draws instead of 81, and no draw which worked before fails. In 46 of the 47 one band cannot be solved alone either, the known problem of single images which the human ruled to leave (`complete/2026/12/adapt-coefficients-far-apart-fail-or-mislead.md`).
- **Values:** returned log likelihoods were off by up to 0.89. Five were compared with 32-digit arithmetic and are now right.
- **Fits of the simulated dataset were not affected:** the closest model with an error above 0.001 is 9,900 below the best log likelihood. With the source dimmed to a total signal-to-noise of 15 and of 5 in each band, the closest model with an error above 0.001 is 240 below the best, so fits of faint sources are not affected either. That is one lens in two bands, at the true lens model, with coefficients in steps of ten.
- **The jumps of both joint likelihoods are flips of one edge of the Delaunay triangulation**, in all 15 followed. They are not part of this fix. See `draft/research/autolens_profiling/several_galaxy_delaunay_jumps_and_samplers.md`.

**Not done:** draw 122 still fails for a reason in the joint solver which was not studied. It is filed as `draft/bug/autoarray/one_colour_regularized_model_still_cannot_be_factorized.md`. Nothing was timed on a GPU. The workspace smoke tests pass (see `complete/2027/01/joint-likelihoods-one-factorization.md`). The README of the results was corrected in PyAutoLabs/autolens_profiling#607.

- pending-release: PyAutoArray@https://github.com/PyAutoLabs/PyAutoArray/pull/814

## Original prompt

# The colour-regularized joint likelihood raises for about a third of its prior

Type: bug
Target: autoarray
Repos:
- PyAutoArray
- autolens_profiling
Themes:
- inversion
- multi-wavelength
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: the `prior_finite` check of `scripts/multi_dataset/delaunay_joint_colour/likelihood_runtime_numba.py --properties` has 47 exceptions in 256 draws instead of 81, and `test__bands_of_very_different_strength__equal_high_precision` passes.
Review-minutes: 8
Unattended: ready
Lane: any
Filed: 2026-12-31

81 of 256 models drawn from the prior of `delaunay_joint_colour` (two bands, `AdaptSplit`, `ColourDifference`) raise `FitException` with numba, so a search excludes them without a warning.

**Studied 2027-01-01, and a fix is written:** commits `3728fc77` and `ee90abc2` on the branch `claude/serene-ritchie-xcte1i` of PyAutoArray, no pull request yet. An independent review found no wrong result; its findings are in the second commit.

| Cause | Draws |
|---|---:|
| The joint solver's own rounding errors; each band can be solved alone | 32, of which the fix solves 31 |
| One band cannot be solved alone either: the known problem of single images, which the human ruled to leave (`complete/2026/12/adapt-coefficients-far-apart-fail-or-mislead.md`) | 49, of which the fix happens to solve 3 |

## Cause

The solver writes the bands as the first one plus differences. If the second band is regularized far more strongly, its rounding errors exceed what the first says about the common value. The fix takes the bands in the order which loses least at the worst pixel.

- **Values were wrong too, not only missing.** In 32-digit arithmetic the log determinants of four models which returned a value were off by up to 0.33, and the log likelihood by up to 0.15. With the fix they agree to about 1e-9. Two of the models which now return a value were checked too: they are right to 6e-4.
- **Fits of this dataset were not affected.** At a good lens model the errors start where the second coefficient is 1,000 times the first, and exceptions at 10,000 times. Those models are 36,000 below the best in log likelihood. Faint sources were not tried.
- **Cost:** none measurable with numba (1.44 s before and 1.46 s after for each model, both timed at once). With JAX on a CPU about 2 to 8 ms for one model and 20 ms for each of a batch of four, of several seconds. No GPU was used.

## The jumps are not part of this

The jumps of both joint likelihoods (up to 181 in log likelihood for models 2e-11 apart, colour; 0.7, same wavelength) are flips of one edge of the Delaunay triangulation. All 15 followed have one flip, and holding the triangulation removes them to 2e-6. They are the known behaviour of `Delaunay`. Near a good model the largest was 3.9 (colour) and 0.13 (same wavelength). See `draft/research/autolens_profiling/several_galaxy_delaunay_jumps_and_samplers.md`.

## Left

1. Review and merge the fix.
2. One draw (122) has a cause in the joint solver and still fails. Why was not studied.
3. Repeat the `--properties` check of `autolens_profiling` with the fix, and correct its README, which says the cause was not studied.

Source: cloud Adaptation session, 2026-12-31 (PyAutoLabs/autolens_profiling#605), and its follow-up of 2027-01-01.
