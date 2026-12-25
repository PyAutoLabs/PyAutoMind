- completed: 2026-12-25
- library-pr: https://github.com/PyAutoLabs/PyAutoArray/pull/787 (merged 667d382f68)
- pending-release: PyAutoArray@https://github.com/PyAutoLabs/PyAutoArray/pull/787
- approved: merged on the human's message in chat, "yes prm on all"
- shift: cloud Growth run, https://github.com/PyAutoLabs/PyAutoMind/issues/665
- summary: NumPy and JAX map tied points on symmetric Delaunay grids to the same source pixel. Random lenses are bit-identical to before.
- witness: partly met: 2 of 10 rotated or shifted lattices still disagree. Refiled as draft/bug/autoarray/jax_delaunay_walk_misses_points_on_the_hull_edge.md.

## Original prompt

# NumPy and JAX map points to different source pixels on symmetric Delaunay grids

Type: bug
Target: PyAutoArray
Repos:
- PyAutoArray
Themes:
- pixelization
Difficulty: medium
Autonomy: supervised
Priority: low
Status: formalised
Consequence: judge
Witness: NumPy and JAX give the same mapping matrix and an evidence equal to 1e-6 for unlensed lattices and a spherical lens with no shear; random lenses are unchanged.
Review-minutes: 8
Unattended: ready
Lane: any
Filed: 2026-12-24

On perfectly regular or symmetric Delaunay source grids (an unlensed lattice, or an exactly spherical lens with no shear), NumPy and JAX can map the same point to different source pixels. Seen for points outside the mesh which are equally far from two mesh points, and for points on the edge of the hull. This changes F itself, and the evidence by up to 1.0 in the spherical case.

It did not occur in the randomly drawn lenses which were compared (largest relative difference 2e-14), so real fits are unlikely to meet it. It matters for tests and toy models. The likely fix is one tie-breaking rule used by both backends.

Source: cloud Growth run, 2026-12-24 (12 bugs); filed at the human's request.
