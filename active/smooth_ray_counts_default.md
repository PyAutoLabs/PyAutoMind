# `Adapt` counts rays smoothly by default

Type: feature
Target: PyAutoArray
Repos:
- PyAutoArray
Themes:
- pixelization
- inversion
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: a default `Adapt` gives the same regularization matrix as `smooth_counts=True`, `smooth_counts=False` gives the matrix of earlier versions, and the PyAutoFit identifier of a default model changes.
Review-minutes: 15
Unattended: ready
Lane: any
Filed: 2026-12-28
Issue: https://github.com/PyAutoLabs/PyAutoArray/issues/801

The human, 2026-12-28, in chat: "Yes do the merge and then do the pr which makes it default. Does AdaptSplit used for delaunay benefit from the same thing?" Follows `complete/2026/12/adapt-smooth-ray-counts.md`.

- On by default in the six `Adapt` schemes and `BrightnessZeroth`; added, on, to the two Matern adapt kernels.
- An ordinary constructor argument, so that fits made before it start again instead of resuming with another likelihood.
- Check the tests and scripts downstream which pin numbers made with the old count.

## Does `AdaptSplit` on Delaunay gain from it? Plan, written before its runs

The simulated lens, starts and settings of the RTU test, with `AdaptSplit` on `Delaunay` and on `DelaunayNN` (400 Hilbert points and 30 zeroed edge points), the option off and on.

1. *Optimiser.* L-BFGS from the same 12 starts. It helps if at least 4 more starts end within 1 of the best log posterior of their own arm. A difference of 1 to 3 is unclear.
2. *Trajectories.* The same 32 draws, 8 leapfrog steps, step sizes 0.4, 0.2 and 0.1. It helps if the mean acceptance is higher by at least 0.05 at any of them and the 95 % bootstrap interval of the paired difference excludes 0.
3. *Jumps.* The largest jumps along three lines through each arm's best model, each found by halving the interval to 1e-10.

Prediction: `Delaunay` still jumps with it on, because the interpolation jumps when two triangles swap their shared edge. `DelaunayNN` does not have that jump, so it should gain more. Adam is left out, because no start succeeded with it on RTU.

## Results (2026-12-28)

**Delaunay with `AdaptSplit`: it helps, but not enough for a gradient search.** The simulated lens of #799, 400 mesh points. The tests and their rules were written in PyAutoMind before the runs.

| `Delaunay` | Off | On |
|---|---:|---:|
| Largest jump in log likelihood along three lines through the same model | 61, 61, 69 | 1.5, 2.2, 2.2 |
| L-BFGS starts within 1 of the best found with the same option | 1 of 12 | 1 of 12 |
| Best log posterior found by any start | 1827.8 | 1867.9 |
| Trajectory acceptance at any step size | 0 | 0 |

- By the rule set beforehand, it does not make either search work on `Delaunay`.
- The jumps which are left mostly come from the mesh. At 14 of the 18 largest, two triangles swap their shared edge at that point; at 18 random places none did. The cause of the other 4 was not looked for.
- The three lines through the same model were added after seeing the first results, where each option was measured around its own best model (off 48, on 2.2).
- The trajectory result says little: neither option had a proper best fit to start from.
- `DelaunayNN` is still running.

**Other repositories**
- PyAutoGalaxy: the 1,191 tests which touch inversions or regularization pass.
- PyAutoLens: 685 pass and one needs new numbers, which are in PyAutoLabs/PyAutoLens#992. Merge that straight after this.
- `autolens_workspace_test` and `autogalaxy_workspace_test`: 42 scripts name one of these schemes and check something. Run on `main` and on this branch, 41 pass on both. `autolens_workspace_test/scripts/misc/jax_assertions/knn_interpolator.py` fails on this branch: it pins an `AdaptSplit` matrix made with a uniform adapt image. It needs new numbers or an image which varies.
- The scripts which pin likelihoods do not change, because they use equal inner and outer coefficients, which make the weights uniform. So they do not test the new default either.
