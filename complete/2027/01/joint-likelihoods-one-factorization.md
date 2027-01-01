# Joint multi-dataset likelihoods: one factorization for the positive-only solve

Shipped 2027-01-01 on the human's "1 looks good prm": PyAutoLabs/PyAutoArray#813, then PyAutoLabs/autolens_profiling#605. A standalone cloud Adaptation session of 2026-12-31, without an issue or a prompt. Heart was RED; the human approved the development ("Yes do it i acknowledge heart go") and then the merge. Every required GitHub check was green, and the full PyAutoArray suite passed on #813 combined with the `main` of that day.

- **numba:** two bands with colour regularization 5.43 to 1.24 s per model, four Euclid exposures 0.83 to 0.71 s, one HST image 0.40 to 0.25 s (Delaunay) and 0.29 to 0.21 s (rectangular). Log likelihoods agree to about 1e-7.
- **JAX:** `positive_only_solver="certified"` now covers inversions with light profiles and coupled bands. It stays opt-in.
- **First standard checks of the joint likelihoods.** Both have jumps, and the colour one raised for 81 of 256 prior draws.

**What the numba speed-up covers:** inversions of at least 300 parameters in which fewer than about 40% of the source pixels are zero, as in the profiling cells above. In the pixelization examples of autolens_workspace 80% are zero. The old solver then does the work, and a likelihood takes the same as before (61 to 67 ms in both).

**Smoke tests, run after the merge with every library at `main` (#813 and #814 included):** all 170 entries pass, 52 of autolens_workspace, 57 of autolens_workspace_test, 16 of autogalaxy_workspace and 45 of autogalaxy_workspace_test. Their images are mostly too small to reach the solver, so 9 pixelization examples were also run at full size with the library before #813 and with `main`. The solutions are the same, and the evidence of the colour example agrees to 1e-9. The euclid, HowToLens and autofit workspaces were not run.

**Not tested:** a GPU.

**Follow-ups:** `draft/research/autolens_profiling/time_the_certified_jax_solver_on_a.md` (GPU) and `complete/2027/01/colour-regularized-likelihood-rejects-a-third-of-its-prior.md` (the exceptions; fixed).

- pending-release: PyAutoArray@https://github.com/PyAutoLabs/PyAutoArray/pull/813
