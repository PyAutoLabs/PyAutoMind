# PointSolver.for_grid does not search the outer half-pixel rim of the grid along its top and bottom edges

Type: bug
Target: PyAutoLens
Repos:
- PyAutoLens
- PyAutoArray
Themes:
- point-source
- cluster
Difficulty: medium
Autonomy: supervised
Priority: high
Status: formalised
Consequence: judge
Witness: images planted uniformly over the FULL extent of the grid passed to `PointSolver.for_grid` (out to the outer pixel edges, including at least 1,000 in the outer half pixel of each of the four edges, each with its source computed as beta = theta - alpha(theta)) are all returned within 0.01 arcsec by `solve`, on the NumPy and JAX paths, for a 0.2 arcsec galaxy grid and a 1.0 arcsec cluster grid; and a unit test asserts that the step-0 triangles cover that full extent.
Review-minutes: 15
Unattended: never
Epic: cluster-pointsolver-speed
Related: `draft/research/autolens_profiling/cluster_point_solver_optimal_setup.md`, `draft/feature/autolens_profiling/point_solver_evidence_move_the_point_solver.md`
Filed: 2026-11-30
Lane: any

## What is wrong

`PointSolver.for_grid(grid=...)` stores its limits at the outermost pixel CENTRES of the grid (`y.min()`, `y.max()`, ...), and `_initial_triangles` tiles from those limits. The tiling covers the pixel-centre box completely, but it reaches the grid's outer edge in y only at the apexes of its triangles: the top and bottom boundary is a zig-zag. About half of the rim between the outer pixel centres and the grid's outer edge, along the two y edges, lies in no step-0 triangle and is never searched. The x edges are covered (the tiling overshoots them).

A user who passes a 7 arcsec grid expects the whole 7 arcsec to be searched. An image in the rim is lost. `solve` logs a warning only when it returns no image at all; when the source has other images, nothing is reported.

## Evidence (2026-11-30, PyAutoLens 8e0c7049d, PyAutoArray 67e7ee4d, PyAutoGalaxy bf4d9552)

Library code only; script `Science/development/point_solver_robust/scripts/_diagnostics_2026-11-30/library_edge_rim.py` on the maintainer's workstation.

- `Grid2D.uniform(shape_native=(35, 35), pixel_scales=0.2)`: stored limits y and x in [-3.4, 3.4]; step-0 tiling extent y [-3.5, 3.5], x [-3.551, 3.551]; 567 of 40,000 uniform points in [-3.5, 3.5]^2 (1.42 %) are in no step-0 triangle, up to 0.098 arcsec from the edge, 563 of them at a y edge.
- `Grid2D.uniform(shape_native=(100, 100), pixel_scales=1.0)` (the cluster workspace set-up): stored limits [-49.5, 49.5]; 187 of 40,000 uniform points in [-50, 50]^2 (0.47 %) uncovered, up to 0.478 arcsec from the edge, all at a y edge.
- Isothermal ellipsoid (Einstein radius 1.2 arcsec) plus external shear, 0.2 arcsec grid, `pixel_scale_precision=0.001`, `magnification_threshold=0.1`, NumPy path: 8 images planted at the deepest uncovered points (|y| 3.402 to 3.409), sources from beta = theta - alpha(theta): 8 of 8 lost (0 images returned). Controls at the same x, 0.3 arcsec further in: 8 of 8 found to 0.0004 arcsec.

Found by an independent review of the certified point-solver prototype, which had inherited this tiling (`Science/development/point_solver_robust/review/review_jax_phase4.md`, finding 1).

## Fix to consider

Tile over the grid's full extent (outer pixel edges) padded by at least one triangle height in y, or offset the rows, so that the union of the step-0 triangles contains the full extent; keep the x coverage. Add the coverage assertion as a unit test.

## Check before shipping

- `for_limits_and_scale` called directly: decide and document whether the limits it is given are the box that is searched, and make the tiling cover it either way.
- The step-0 triangle count rises slightly, so the JAX static vertex table, any golden step-0 counts in tests, and the cluster and point-source profiling baselines move. Report the change in count for the 0.2 and 1.0 arcsec grids.
- Images just outside the stored extent: state whether they are returned or dropped, and keep that consistent between the NumPy and JAX paths.

<!-- formalised by the Intake (Conception) Agent on 2026-11-30 from file:/tmp/claude-1000/-home-jammy-Science/92737f1c-41b6-49d7-a10d-19a764e6c977/scratchpad/intake/rim.md -->
