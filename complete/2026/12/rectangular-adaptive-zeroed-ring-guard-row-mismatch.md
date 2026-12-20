# Rectangular adaptive meshes: zeroed set matches the true guard cells

Shipped in the cloud Growth mini-shift 2026-12-20 (digest PyAutoMind#644): https://github.com/PyAutoLabs/PyAutoArray/pull/756, merged by a human-typed /prm.

Confirmed on main: on adaptive rectangular meshes, node rows 0 and 1 and columns 0 and n-1 get no mapping, while row n-1 is live. `zeroed_pixels` zeroed live row n-1 and left dead row 1 free. Fix (decision-taken): a new `rectangular_adaptive_guard_pixel_list_from` (rows 0 and 1, columns 0 and n-1) is used by the adaptive meshes. `RectangularUniform` keeps its symmetric ring. No geometry moves. Witness: `zeroed_pixels` equals the zero-column-sum set (4 meshes; failed on main). The `test_numerics_audit.py` pin of the old overlap was updated. On a synthetic inversion the evidence-like value improves by 0.3-1.0 per adaptive mesh. Not checked: autolens_workspace_test `mesh_magnification.py` likelihood/mu.

## Original prompt

# Rectangular adaptive meshes: zeroed_pixels ring zeroes a live row and misses a dead guard row

Type: bug
Target: autoarray
Repos:
- PyAutoArray
Themes:
- pixelization
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Epic: cluster-strong-lensing
Filed: 2026-10-28
Lane: any

Found during Source & Cluster arc phase 4a (PyAutoArray#659); human said "file this yes" (2026-10-28).

On the adaptive rectangular meshes (RectangularBilinearAdapt*, RectangularRTUAdapt*) the guard ring is
lopsided in y. Node rows map to unit-CDF `U_y = (n_y - r - 1)/(n_y - 3)` (mesh_geometry/rectangular.py
`edges_transformed`), so rows 0 and 1 are dead guard rows (U_y > 1, no data mapped), while row n-1
(U_y = 0 edge) is LIVE. Columns are symmetric (0 and n-1 are guards). The `zeroed_pixels` outer-ring
edge zeroing assumes a symmetric one-pixel guard ring, so it forces live row n-1 to zero and leaves dead
guard row 1 unzeroed (free to take arbitrary values only constrained by regularization).

Work: confirm with a mapping-matrix column-sum per row; decide the right fix (make the node layout
symmetric, or make the zeroed set match the true guard rows) and its effect on reconstructions,
regularization and the phase-4a area tests
(test_autoarray/inversion/pixelization/mesh_geometry/test_areas_for_magnification.py, which pins guard
cells = zero area/zero mapping but deliberately not this mismatch). Measure likelihood/μ change on
autolens_workspace_test scripts/imaging/mesh_magnification.py.
