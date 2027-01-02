# Colour-regularized joint likelihoods: bands in a chain solved one at a time

Shipped 2027-01-02 on the human's "Yeah do it good work": PyAutoLabs/PyAutoArray#815, then PyAutoLabs/autolens_profiling#609. A standalone 4-hour cloud session of 2027-01-01 ("yes run the 4 hour session"), without an issue or a prompt. Heart was RED; the human's answers approved the development and then the merge. Every required GitHub check was green. This is the block-tridiagonal route of `draft/feature/autoarray/joint_inversion_epic.md`.

- **Speed**, NumPy / numba, one thread, 4-core cloud container, 1280 source pixels per band, seconds per likelihood: 2 bands 1.37 to 0.86, 3 bands 3.15 to 1.51, 4 bands 7.29 to 2.09, 6 bands 17.6 to 3.72, 9 bands 8.24 (before: a crash; 42.3 by the dense route with the crash fixed). Log likelihoods agree to 3e-8.
- **24 models of three bands with regularization coefficients from their whole prior:** median 13.0 to 4.1 s. Four are too badly conditioned for the new route and take as long as before. Eight raise an exception before and after.
- **Crash fixed:** `np.linalg.cholesky` ends the process for matrices above about 10000 rows on one thread, with the OpenBLAS 0.3.34 of NumPy 2.5.5. Matrices of at least 8000 rows now use SciPy, also in inversions of one dataset.
- **Unchanged:** the JAX route, and bands which are not tied in a chain.
- **Review:** two rounds by a separate agent found four ways to a wrong determinant or reconstruction, all fixed with tests. The last fix was checked with the reviewer's scripts, not by a third round. Known limit: a curvature matrix whose entries cancel to about 1e-15 can have errors which the estimate does not see; the dense route has errors of the same size there.
- **Tests:** the full PyAutoArray suite, the joint tests of PyAutoGalaxy and PyAutoLens, and all 170 smoke entries of autolens_workspace, autogalaxy_workspace and their `_test` versions. Most smoke images are too small to reach the new code.

**Not tested:** a GPU.

- pending-release: PyAutoArray@https://github.com/PyAutoLabs/PyAutoArray/pull/815
