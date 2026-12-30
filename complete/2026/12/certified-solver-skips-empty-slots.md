# The certified point solver skips empty slots: the cluster likelihood is 39% faster on CPU

Shipped 2026-12-30 on the human's "Prm all": PyAutoLabs/PyAutoLens#997. Found by the cloud Adaptation shift of 2026-12-29. Heart showed no merge freeze, and every GitHub test was green. `test_autolens/point` passed before the merge (595 tests, 1 expected failure).

- **What changed.** Every level of the certified solver worked on 128 slots, although an ordinary cluster model fills 3 to 26. A level now runs on 32 first, and on all 128 only if those are too few for a model of the batch. Only `autolens/point/solver/certified/search.py` changed.
- **On one CPU core with JAX** the cluster likelihood is 39% faster for 100 models at once, 32% for one and 32% for the gradient. Pandora gains 28 to 29%. Compiling takes up to 12 s longer.
- **Same answers:** identical log likelihoods and gradients, and the same images and flags in 7,940 solves.

**Not tested:** a GPU. The PR asked for a GPU timing before the merge, and none was made. If a GPU run turns out slower, limit the change to CPUs. Also not tested: RAL's CPUs, several threads, and models that need 256 or 512 slots. Plan and measurements: `wiki/research/adaptation_point_solver_breakdown.md` in autolens_profiling (PyAutoLabs/autolens_profiling#603).

- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/997
