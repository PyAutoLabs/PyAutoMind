# Joint inversion phase 4c, second half: runs of record and the Insight entry

Type: feature
Target: autolens_inference
Repos:
- autolens_inference
- PyAutoInsight
Themes:
- multi-band
- pixelization
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Unattended: no
Lane: ral
Epic: joint-inversion
Phase: 4c
Filed: 2026-12-22

The code half of phase 4c shipped as autolens_inference#92 (record: `complete/2026/12/joint-inversion-p4c.md`): the `multi_dataset/delaunay_joint` chain and its test-mode pilots. No validation row exists.

Blocked until a tagged release of PyAutoArray, PyAutoGalaxy and PyAutoLens contains joint fits, because validation rows pin a release.

Then:

1. Write the submits: `jax_gpu_dense_fp64` (A100) and `numba_cpu_sparse_fp64` (`--partition=ral` only), two seeds each. Read `policy/hpc_ral.md` first. The leaf is `scripts/multi_dataset/delaunay_joint/validation/euclid_slam.py`.
2. Get the human's go for each packet before anything is submitted.
3. Commit the rows, then regenerate the exports in a second commit: they stamp the commit they describe.
4. Add the PyAutoInsight entry from the measured rows.

Not yet run at all: a full-length chain on any route, and the GPU route.
