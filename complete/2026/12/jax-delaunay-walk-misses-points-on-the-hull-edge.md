- completed: 2026-12-26
- library-pr: https://github.com/PyAutoLabs/PyAutoArray/pull/792
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/667

One of six fixes in PyAutoArray#792, merged on 2026-12-26 on the human's `/prm`. Its pending release is tracked in `adapt-fixed-jitter-wrong-at-tiny-coefficients.md`.

- **What changed:** triangles of no height along the hull, which rounding adds on rotated or shifted lattices, are left out of the search.
- **Witness met:** all 50 lattices tried agree between NumPy and JAX, and 40 random meshes are bit-identical to `main`.
- **Left, not filed:** on lattices 1000 times or more farther from the origin than their size, 24 rows still differ, where `main` had 202.

## Original prompt

# JAX says a point on the edge of a Delaunay mesh is outside it

Type: bug
Target: PyAutoArray
Repos:
- PyAutoArray
Themes:
- inversion
Difficulty: medium
Autonomy: supervised
Priority: low
Status: draft
Consequence: judge
Witness: for the lattice below, NumPy and JAX map every point to the same source pixels, and random lenses stay bit-identical on both backends.
Review-minutes: 10
Lane: any
Filed: 2026-12-25

The part of `complete/2026/12/numpy-jax-mapping-ties-on-symmetric-source-grids.md` that PyAutoLabs/PyAutoArray#787 did not fix. Of 10 rotated or shifted regular lattices with points on the hull edge, 2 still disagree (129 and 176 points). The JAX triangle search says "outside" for points that are inside a triangle.

To reproduce: a 20x20 lattice of half-width 0.1, rotated by 0.3 rad and offset by (1, 0.7).

Only regular grids are affected, so real fits should not be. The fix changes JAX results there.
