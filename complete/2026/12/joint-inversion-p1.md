## Summary
Joint inversion phase 1, merged 2026-12-18. `aa.JointInversion` combines inversions of several datasets after each is built, reading only each one's `curvature_matrix` and `data_vector`, with two routes: `summed` (matrices added key by key) and `independent` (uncoupled groups solved separately, `jax.vmap` across identical groups under JAX). It implements the design note signed off on PyAutoArray#733 (D1, D2, D5, D6, D7b, D9, D10, D13).

## Changed
- PyAutoArray (PyAutoLabs/PyAutoArray#748): new `autoarray/inversion/inversion/joint/` package (`aa.JointInversion`, `aa.JointSolvePlan`); `mapped_reconstructed_data_dict_from` / `mapped_reconstructed_operated_data_dict_from` on every inversion; `AbstractMesh.interpolator_from(..., relocate_mesh_grid=True)`; `source_plane_mesh_grid_relocated` on the preloads. Additions only.

## Verification
- CI green on 80e1bd52 (3.12, 3.13, unittest-nojax). The first run failed unittest-nojax: two KNN cases of `test_relocate_mesh_grid.py` imported jax. Fixed in-session on 2026-12-18 by skipping only the KNN mapping cases without jax (12 pass, 2 skip with jax hidden; 14 pass with jax).
- Merged by the human's /prm, 2026-12-18 (f2fc5152).

## Follow-up
- Decisions the PR flagged as `decision-taken` (diagonal floor carried once, `param_index_list` on `JointInversion`, flux scale in views, `settings=None` default, NumPy-only empty-`F` check, stricter key validation) stand as merged.
- Next: epic joint-inversion phase 1b, `joint_inversion_p1b_dataset_model_linear_map`.

- pending-release: PyAutoArray@https://github.com/PyAutoLabs/PyAutoArray/pull/748

## Original prompt

# Joint inversion phase 1: `aa.JointInversion` with the summed and independent routes

Type: feature
Target: PyAutoArray
Repos:
- PyAutoArray
Themes:
- multi-band
- pixelization
- jax-compile
- numba-cpu
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: in PyAutoArray's unit tests, a `JointInversion` of one child equals that inversion to machine precision (≤ 1e-10 relative, every evidence term, on the mapping, sparse and numba-sparse imaging paths and the interferometer path); N summed children on one mesh equal one inversion on the stacked operated mapping matrix (≤ 1e-10); the independent route equals the sum of the single evidences (≤ 1e-10); all of these also hold under JAX (≤ 1e-8), and a jitted likelihood does not retrace as regularization coefficients vary.
Review-minutes: 30
Unattended: ready
Issued: 2026-12-17
Verified: 2026-12-17 98b299d3 (PyAutoArray)
Lane: any
Epic: joint-inversion
Phase: 1
Filed: 2026-12-11

Phase 1 of the `joint-inversion` epic (`draft/feature/autoarray/joint_inversion_epic.md`). It implements the design note on PyAutoArray#733 (phase 0), signed off by the human. Read that note's D1, D2, D5, D6, D7b, D9, D10 and D13 and the "Locked API sketch" before planning. One PR in PyAutoArray. Nothing in PyAutoGalaxy, PyAutoLens or any workspace changes in this phase.

The design note is at https://github.com/PyAutoLabs/PyAutoArray/issues/733#issuecomment-7626706949 and was signed off by the human on 2026-12-11 (proposals P1–P5 accepted; multi-wavelength adapt image = reference band).

## Scope

Combine per-dataset inversions after they are built (R1), linking linear objects by key (R2). Ship the solve planner with two routes:

- **`summed`**: one band. `F = Σ f_i² F_i`, `D = Σ f_i D_i`, and `H` from the band's reference child.
- **`independent`**: several uncoupled groups, each solved as `summed`. The evidence terms are summed over groups. Under JAX, groups of equal size are stacked and `vmap`ped; otherwise they loop.

The route interface must let `coupled_dense` (phase 5) and `coupled_block_tridiagonal` (after 8b) be added as new classes with no change to `JointInversion`.

## Locked decisions implemented here

- **D1: Composition, not a new formalism.**
  - New package `autoarray/inversion/inversion/joint/` containing `JointSolvePlan`, `JointRoute`, `InversionJointGroup(AbstractInversion)`, `JointInversion` and `InversionJointView`.
  - Children are read only through `curvature_matrix` and `data_vector`.
  - The group subclasses `AbstractInversion`, so the existing reconstruction, positive-only, edge-zeroing, Cholesky-sharing, NNLS-factor log-det and grounded pseudo-determinant paths are inherited, not rewritten.
  - Views give per-child quantities with the joint solution. The joint-only terms (`regularization_term` and both log-dets) raise `InversionException` on a view.
- **D2: Keys are per linear object.**
  - Children's linear objects carry opaque hashable keys. Parameters are scatter-added where keys coincide and placed side by side where they differ.
  - A key present in some children only is legal.
  - A key with empty `F` raises.
  - Mismatched objects under one key raise, naming the key and children.
  - Mappers under one key must share the same preloaded mesh array object (R5.5).
- **D5: Static planning.**
  - Groups are the connected components of the dataset graph (shared keys, later cross-regularization objects).
  - The plan holds Python ints and tuples only. No branch reads a parameter value.
  - Identity index maps (the summed case) are detected and take the plain-sum path.
- **D6: Positive-only.** Every group goes through the existing `reconstruction_positive_only_from`. `ids_to_keep` are the representative mappers' zeroed pixels in joint indices.
- **D7b: Mesh relocation pass-through.**
  - `AbstractMesh.interpolator_from(..., relocate_mesh_grid: bool = True)` on the Delaunay family (`Delaunay`, `DelaunayNN`, `KNearestNeighbor`, `KNNBarycentric`). With `False`, the given mesh grid is used as is, and the data grid still relocates against its own border.
  - `AbstractPreloads` / `PreloadsImaging` gain `source_plane_mesh_grid_relocated: bool = False`.
  - Rectangular meshes raise `InversionException` if passed `relocate_mesh_grid=False`, because they rebuild their mesh from the dataset's own grid (design note D7). They must not silently ignore it.
- **D9:** `H` comes from the representative child of each key: the band's reference dataset.
- **D10:** Every child inversion class gains `mapped_reconstructed_data_dict_from(reconstruction)` and `mapped_reconstructed_operated_data_dict_from(reconstruction)`. The existing properties call them with `self.reconstruction` and stay byte-identical.
- **D13:** `JointInversion(..., flux_scale_list=None)` applies `f_i² F_i` and `f_i D_i` at combine time. The default is all ones.

## Files

New:
- `autoarray/inversion/inversion/joint/{__init__,plan,joint,group,view}.py`
- exports `aa.JointInversion` and `aa.JointSolvePlan` in `autoarray/__init__.py`

Changed:
- `autoarray/inversion/inversion/abstract.py`: abstract `mapped_reconstructed_*_dict_from`
- `inversion/inversion/imaging/mapping.py`, `imaging/sparse.py`, `imaging_numba/sparse.py`
- `inversion/inversion/interferometer/{mapping,sparse,matrix_free}.py`, `interferometer_numba/sparse.py`
- `inversion/mesh/mesh/abstract.py`, `mesh/delaunay.py`, the rectangular meshes (the raise)
- `preloads/abstract.py`, `preloads/imaging.py`
- `autoarray/fixtures.py`, if the tests want a two-dataset fixture on one mesh

## Tests (`test_autoarray/inversion/inversion/joint/`)

1. **N = 1 parity.** Covers `reconstruction`, mapped data, `regularization_term`, both log-dets and the `fit_util.log_evidence_from` value, at ≤ 1e-10 relative, for:
   - mapping, sparse and numba-sparse imaging, and an interferometer child;
   - positive-only (fnnls factor path) and positive-negative (Cholesky path);
   - Constant (grounded pdet) and AdaptSplit;
   - linear functions + Delaunay.
2. **Summed equals stacked.** Three children on one mesh object against one `InversionImagingMapping` on the vstacked operated mapping matrix with concatenated data and noise: evidence ≤ 1e-10.
3. **Independent equals the sum of singles.** Three bands, ≤ 1e-10. Under JAX the equal-size `vmap` path equals the loop.
4. **Errors.**
   - Mismatched meshes raise.
   - Mismatched structure under one key raises, naming the key.
   - A key in one child only gets its own block.
   - A key with empty `F` raises.
5. **Flux scale.** `flux_scale_list` equals rescaling that child's data and noise by `1/f`.
6. **Static route.** A `jax.jit` function of the regularization coefficient does not retrace as its value changes (count traces), and the plan contains no arrays.
7. **D7b.**
   - A reference mapper built with a pre-relocated mesh and `relocate_mesh_grid=False` is bit-identical to today's mapper.
   - A second dataset with a different mask gets identical mesh vertices (0 differ; the E2 regression).
   - Rectangular meshes raise on `relocate_mesh_grid=False`.
8. **Reconstruction argument.** `mapped_reconstructed_*_dict_from(inv.reconstruction)` equals the existing properties on every child class.
9. Tests 1–3 under JAX (≤ 1e-8), skipped when JAX is absent.

## Out of scope

- Cross-dataset or colour regularization and the coupled routes (phase 5).
- The `DatasetModel` linear map, `flux_scale` on `DatasetModel` and `from_wcs` (phase 1b).
- Rectangular meshes sharing a mesh-defining grid (a separate PyAutoArray item).
- Any Fit, Analysis, Result, visualizer or aggregator (phase 2a/2b).
- Changes to today's `shared_preloads` behaviour (phase 2b, after the human confirms P1).
- Padding-and-`scan` across datasets.
- Workspace scripts and docs.

## Answers from the human
- Q54 (2026-12-17, ruling claimed, shift 2026-12-12-pm): (a) gate cleared: interferometer-dirty-map-noise shipped and its PyAutoArray claim is released; phase 1 can start.
