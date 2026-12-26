# DelaunayNN: remove the likelihood steps caused by the split regularization's areas

Type: research
Target: PyAutoArray
Repos:
- PyAutoArray
- autolens_profiling
Themes:
- pixelization
- inversion
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: with the new areas, the property check of the imaging DelaunayNN cell has smooth narrow slices on NumPy and JAX, and a results note compares the log evidence and lens parameters of at least one fit with the old and new areas.
Review-minutes: 15
Unattended: ready
Lane: any
Filed: 2026-12-26

The roughness of Delaunay likelihoods was accepted as built in on 2026-11-02 (triangle flips). For `DelaunayNN` that is not the whole story. At a flip its image weights and chi-squared are continuous. The step, up to 0.43 in log evidence, is all in the regularization matrix.

`split_points_from` sets the arms of each cross from `barycentric_dual_area_from`, a third of the triangles around a source pixel. That jumps at a flip. The Voronoi cell area does not. Swapping it in on the numba route made all three narrow slices (1e-5 apart) smooth, where all three had jumps.

Evidence and a working patch: PyAutoLabs/autolens_profiling#592, `wiki/research/adaptation_imaging_properties.md` and `scripts/misc/hazards/delaunay_nn_voronoi_areas.py`.

To settle:

- It changes the regularization, so it changes the evidence. How much, on a real fit?
- `use_voronoi_area` was removed in `f60bb2fa` (2026-02-20). Was there a reason? Cells at the edge of the mesh can be very large or, in the patch's formula, negative.
- Does the JAX gradient then agree with finite differences? That is what a gradient sampler needs.
- A few steps remain (up to 0.42) with no triangle changing. They look like points crossing the outer edge of the mesh, where the library uses the nearest vertex.

Related: `draft/research/autolens_profiling/densely_non_smooth_pixelized_likelihoods_what_gr.md`.

Source: cloud Adaptation shift, 2026-12-26.
