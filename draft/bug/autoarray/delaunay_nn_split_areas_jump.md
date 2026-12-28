# `DelaunayNN`: the likelihood jumps because the split cross uses triangle areas

Type: bug
Target: PyAutoArray
Repos:
- PyAutoArray
Themes:
- pixelization
- inversion
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: two source meshes on either side of a triangle swap give the same split points to 1e-6, on NumPy and JAX.
Review-minutes: 15
Unattended: ready
Lane: any
Filed: 2026-12-28

The human, 2026-12-28, in chat: "i want you to investigate the jumps in NN". Follows `complete/2026/12/smooth-ray-counts-default.md`.

**Cause.** The interpolation weights of `DelaunayNN` are continuous when two triangles swap their shared edge. The split regularizations also need an area for each mesh pixel, to set how far the four cross points are from it. That is one third of the area of the triangles which touch the pixel (`barycentric_dual_area_from`, and a copy inside `jax_delaunay_nn`), and it jumps at a swap.

**Evidence.** One simulated lens, 430 mesh points, `AdaptSplit` with smooth counts, the 18 largest jumps along three lines through one model:

- At each of the 18, exactly one pair of triangles swaps, and only the cross points of its four pixels move (by 0.0013 to 0.036 arcsec).
- The interpolation weights of the rays, the curvature matrix and the regularization weights do not change there.
- With the areas held fixed across the jump, it falls from 1.9 to 5e-8, and from 0.04-0.14 to about 1e-7.

**Candidates for the area.** `voronoi`: the area of the pixel's Voronoi cell, from the same triangles, with the present area for pixels on the hull, whose cells are not bounded. `power4`: `sqrt(6.0268 / sum_j d_ij^-4)` over all other mesh points, which uses no triangles and equals the cell area on a square lattice.

## Plan, written before its runs

1. *Jumps.* The largest jumps along lines through two models, for each area.
2. *Optimiser.* The same 12 L-BFGS starts as before, for each candidate. It helps if at least 4 more starts than the 1 of 12 found with the present area end within 1 of the best log posterior of their own arm. A difference of 1 to 3 is unclear.
