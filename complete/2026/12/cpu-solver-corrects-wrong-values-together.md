- completed: 2026-12-26
- library-pr: https://github.com/PyAutoLabs/PyAutoArray/pull/795
- pending-release: PyAutoArray@https://github.com/PyAutoLabs/PyAutoArray/pull/795

PyAutoArray#795 and its research, autolens_profiling#593, merged on 2026-12-26 on the human's word. There was no GitHub issue or prompt: it followed the late-model profiling in `evidence-determinants-reuse-solver-factor.md`.

- **What changed:** the CPU positive-only solver corrects all its wrong values in one step, updating the Cholesky factor it already has. It used to correct one per step, with a whole solve in each. The one-at-a-time steps still run afterwards and decide the solution. JAX uses another solver.
- **Result:** median whole-likelihood time saved is 4 to 7% on late imaging Delaunay models, 7% over a whole search, 16% and 12% on interferometer Delaunay and rectangular, 0 to 6% on other pixelized sources, nothing on MGE. Log likelihoods agree to 7 parts in 10^11.
- **Close call:** poor many-galaxy Delaunay models were 3.1% slower at first and 4.8% faster in the one planned repeat.
- **Stop here:** at least 28 of the solve's 64 ms is one factorisation it needs, so little is left in this solver for late models.
- **Tried and dropped:** stopping `initial_passive_set_from` earlier (`stop_at` 60) saved at most 3 ms and broke 9 tests.
- **Not tested:** more threads, other machines.

Evidence: autolens_profiling `wiki/research/adaptation_nnls_block_moves.md`.
