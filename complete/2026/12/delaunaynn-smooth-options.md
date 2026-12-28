# `DelaunayNN`: options which remove the jumps of its likelihood, and a fade for the smooth ray count

Shipped 2026-12-28 on the human's "yes watch it, then prm when green", for PyAutoLabs/PyAutoArray#804: PyAutoLabs/PyAutoArray#805. Heart was RED; the human approved the development while RED and then this merge. Every required GitHub check was green.

- **Fade.** With smooth counts the signal of a mesh pixel jumped to zero as its last data point left (0.58 in log likelihood in the largest case, on `DelaunayNN`). Below 0.1 data points of summed weight it now falls to zero. This changes the evidence of fits made on `main` between #802 and #805, without a new identifier.
- **Options of `DelaunayNN`, off by default.** `split_areas="voronoi"` or `"distance"`, and `outside_hull="edge"`. Fits which use neither keep their identifier.
- **Result, one simulated lens.** L-BFGS starts at the best fit: 1 of 12 by default, 5 with `voronoi` and `edge`, 8 with `distance` and `edge`, 11 with RTU. `distance` is another regularization, so its higher score does not show a better search.
- **Left.** A jump of about 0.02 when a pixel joins or leaves the outer edge, and up to 2.8 there with `voronoi`.

**Not tested:** a real lens, a second simulated lens, a Nautilus fit with the options. All of it is in `draft/research/autoarray/make_delaunay_smooth.md`. Scripts and results: the branch `claude/optimistic-lamport-a2t7zf` of `autolens_profiling`, `scripts/misc/hazards/delaunay_smooth/`.

- pending-release: PyAutoArray@https://github.com/PyAutoLabs/PyAutoArray/pull/805

## Original prompt

# DelaunayNN: remove the likelihood steps caused by the split regularization's areas

Type: research
Target: PyAutoArray
Repos:
- PyAutoArray
- autolens_profiling
Themes:
- pixelization
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: at a swap of two triangles the split areas of `voronoi` and `distance` do not jump, the signal of a pixel falls to zero as its last data point leaves, and a `DelaunayNN` without options keeps its identifier.
Review-minutes: 15
Unattended: ready
Lane: any
Filed: 2026-12-26
Issue: https://github.com/PyAutoLabs/PyAutoArray/issues/804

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

## Second look, 2026-12-28

The human, in chat: "i want you to investigate the jumps in NN". The same cause was found again, without this prompt having been read first.

**Evidence.** One simulated lens, 430 mesh points, `AdaptSplit` with smooth counts, the 18 largest jumps along three lines through one model:

- At each of the 18, exactly one pair of triangles swaps, and only the cross points of its four pixels move (by 0.0013 to 0.036 arcsec).
- The interpolation weights of the rays, the curvature matrix and the regularization weights do not change there.
- With the areas held fixed across the jump, it falls from 1.9 to 5e-8, and from 0.04-0.14 to about 1e-7.

**Candidates for the area.** `voronoi`: the area of the pixel's Voronoi cell, from the same triangles, with the present area for pixels on the hull, whose cells are not bounded. `power4`: `sqrt(6.0268 / sum_j d_ij^-4)` over all other mesh points, which uses no triangles and equals the cell area on a square lattice.

## Plan, written before its runs

1. *Jumps.* The largest jumps along lines through two models, for each area.
2. *Optimiser.* The same 12 L-BFGS starts as before, for each candidate. It helps if at least 4 more starts than the 1 of 12 found with the present area end within 1 of the best log posterior of their own arm. A difference of 1 to 3 is unclear.

**Changed before the optimiser runs, after the first scans:**

- `voronoi` is dropped. A pixel which joins or leaves the hull switches between the two formulas, which left a jump of 2.8.
- `power4` left jumps of 0.02 or less. At the four looked at, no triangle changes: an image ray outside the hull, or crossing it, changes its nearest vertex.
- `edge` is added for those: a point outside the hull is interpolated at the nearest point of the hull's boundary, between the two vertices of that edge. It takes the four jumps to 1e-7 or less.
- The optimiser is run for `power4` and `edge` together, with the rule above. The trajectory test of `complete/2026/12/smooth-ray-counts-default.md` is run from its best model: it helps if the mean acceptance is higher by at least 0.05 at any step size than with the present code, with a 95 % interval which excludes 0.

### Scans with `power4` and `edge`

Jumps above 1e-6 along lines through two models: one of 0.02 near the first, and a pair of 0.58 on one line near the second. The present code has 1.9 and 2.8 there.

- *The 0.02.* A pixel of the image mesh comes out through the hull, so the edge which outside points use changes. Not fixed.
- *The 0.58.* Not a mesh problem. The last ray leaves a pixel, and with smooth counts the pixel keeps the signal of that ray until its weight is exactly zero, then has none. Its regularization weight went from 0.24 to 5244. **This is in the default merged today (PyAutoArray#802)**, for every mesh; the old count fell to zero smoothly there.
- *Trial fix.* Below `f` rays of total weight, multiply the signal by `2x / (1 + x^2)` with `x = weight / f`. Pixels above `f` are unchanged. The pair falls to about 0.01, which is steep and not a jump: the signal is raised to a power below 1. The log likelihood changes by at most 0.1 for `f = 0.1` and 1.8 for `f = 1` at the two models. On RTU nothing changes at 6 models.

### Optimiser

`power4` and `edge`: 8 of 12 L-BFGS starts end within 1 of the best (1935.1), against 1 of 12 with the present code. By the rule it helps.

But `power4` is another regularization, not only a smoother one. Its cross points are about 30 % closer in for a typical pixel. At its best model the log likelihood is 1950.3, against 1845.4 with the present areas and 1839.7 with `voronoi`. So 1935 is not to be compared with the 1901 of the present code.

**Added now, before its run:** the same 12 starts with `voronoi` and `edge`. It is close to the present regularization, so it tests whether smoothness alone is enough. Same rule.

### All results, 2026-12-28

One simulated Euclid-like lens, 430 mesh points, `AdaptSplit` with smooth counts.

| | Present code | `voronoi` + `edge` | `power4` + `edge` |
|---|---:|---:|---:|
| L-BFGS starts within 1 of the best of their arm (needs 5) | 1 of 12 | 5 of 12 | 8 of 12 |
| Best log posterior | 1903.2 (Nelder-Mead; L-BFGS 1901.2) | 1905.2 | 1935.1 |
| Trajectory acceptance, step 0.4 / 0.2 / 0.1 | 0.11 / 0.50 / 0.75 | not run | 0.14 / 0.74 / 0.87 |

- Both pass the optimiser rule, `voronoi` only just.
- `power4` passes the trajectory rule at 0.2: +0.24, 95 % interval 0.08 to 0.41.
- `power4` is a different regularization. The present code, searched from the best `power4` model without gradients, ends at 1903.1. So about 30 of the 34 is the regularization and not the search.
- The trajectories of the two columns are around their own best models.
- RTU did better in the same tests: 11 of 12 starts, acceptance 0.77 / 0.97 / 0.997.

**Not tested:** a real lens, a second simulated lens, a Nautilus fit, `Delaunay`, larger meshes, the run time of the new formulas, `edge` on its own.

## Built, 2026-12-28

The human, in chat, to the list "fade fix now, keep RTU for gradient searches, add the edge fix and both areas as options": "Yes do all that and then give me a follow up prompt to more extensively investigate how to make Delaunay smooth".

PyAutoLabs/PyAutoArray#805 (draft) has the fade and the options `split_areas` and `outside_hull`, off by default. `power4` is called `distance` there. The comparison on real fits, which this prompt first asked for, and everything else that is open moved to `draft/research/autoarray/make_delaunay_smooth.md`.
