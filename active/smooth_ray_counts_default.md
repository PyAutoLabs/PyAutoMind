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
