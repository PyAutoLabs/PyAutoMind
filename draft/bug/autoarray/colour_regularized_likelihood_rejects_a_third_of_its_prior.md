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
Witness: the `prior_finite` check of `scripts/multi_dataset/delaunay_joint_colour/likelihood_runtime_numba.py --properties` has clearly fewer than 81 exceptions in 256 draws, or a note says why these models are not worth fitting; log likelihoods of the models which work now are unchanged to 1e-6.
Review-minutes: 8
Unattended: ready
Lane: any
Filed: 2026-12-31

81 of 256 models drawn from the prior of `delaunay_joint_colour` (two bands, `AdaptSplit`, `ColourDifference`) raise `FitException` with numba, because a matrix cannot be factorized. A search draws another model, so nothing crashes, but this part of the prior is excluded without a warning. The joint likelihood of one wavelength has none in 256.

It does not come from PyAutoArray#813: 12 of the 81 were also run with the library before it, and all fail.

| Largest ratio of outer to inner regularization coefficient in a band | Failed |
|---|---:|
| at least 1e4 | 57 of 108 |
| below 1e4 | 24 of 148 |

- **The first row** looks like the known problem of single images, `adapt_coefficients_far_apart_fail_or_mislead.md`, where the recommendation is to leave it.
- **The second row is new.** The messages name a failed Cholesky factorization, one with a diagonal of 6e16.

**First step:** find which matrix fails for the 24 models, and how far below the best model they are in log evidence. If they are far below it, as for single images, leaving it is an option.

**Not checked:** JAX, which would return NaN instead of raising.

Source: cloud Adaptation session, 2026-12-31 (PyAutoLabs/autolens_profiling#605).
