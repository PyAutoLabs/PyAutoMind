# Joint multi-dataset likelihoods: one factorization for the positive-only solve

Shipped 2027-01-01 on the human's "1 looks good prm": PyAutoLabs/PyAutoArray#813, then PyAutoLabs/autolens_profiling#605. A standalone cloud Adaptation session of 2026-12-31, without an issue or a prompt. Heart was RED; the human approved the development ("Yes do it i acknowledge heart go") and then the merge. Every required GitHub check was green, and the full PyAutoArray suite passed on #813 combined with the `main` of that day.

- **numba:** two bands with colour regularization 5.43 to 1.24 s per model, four Euclid exposures 0.83 to 0.71 s, one HST image 0.40 to 0.25 s (Delaunay) and 0.29 to 0.21 s (rectangular). Log likelihoods agree to about 1e-7.
- **JAX:** `positive_only_solver="certified"` now covers inversions with light profiles and coupled bands. It stays opt-in.
- **First standard checks of the joint likelihoods.** Both have jumps, and the colour one raised for 81 of 256 prior draws.

**Not tested:** a GPU, and the workspace smoke tests.

**Follow-ups:** `draft/research/autolens_profiling/time_the_certified_jax_solver_on_a.md` (GPU) and `draft/bug/autoarray/colour_regularized_likelihood_rejects_a_third_of_its_prior.md` (the exceptions; cause found).

- pending-release: PyAutoArray@https://github.com/PyAutoLabs/PyAutoArray/pull/813
