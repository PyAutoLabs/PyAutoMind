# Joint inversion phase 4b: profile the same-wavelength joint likelihood

Type: feature
Target: autolens_profiling
Repos:
- autolens_profiling
Difficulty: medium
Autonomy: supervised
Priority: high
Status: formalised
Consequence: judge
Witness: `multi_dataset/delaunay_joint/euclid` runtime and breakdown rows run on every planned setup with a `match` parity witness
Unattended: no
Lane: any
Epic: joint-inversion
Filed: 2026-12-22
Issued: 2026-12-22

Phase 4b of `draft/feature/autoarray/joint_inversion_epic.md`, design D12. The 4a Eyes review passed on 2026-12-22.

Add the likelihood `multi_dataset/delaunay_joint` to `autolens_profiling`: `AnalysisImagingJoint` on four Euclid (0.1") exposures with sub-pixel dithers and a 0.5 degree roll spread, one Delaunay source.

- One shared driver, and runtime and breakdown scripts for the JAX and numba routes, as for `multi_dataset/delaunay`.
- Setups first: `jax_gpu_dense_fp64` (A100) and `numba_cpu_sparse_fp64` (many-core CPU); the secondary setups are those the matrix plans for `multi_dataset/delaunay`.
- Registry: the cell, with `delaunay_joint` before `delaunay` in `model_patterns`.
- Laptop pilots only. The rows of record come from RAL on a tagged release which contains joint fits, after the human's go for that packet. The Pulse designations (`gpu_a100`, `cpu_many_core`) follow from those rows.
