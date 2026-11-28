# DelaunayNN: is a NaN likelihood the right response to failed natural-neighbour rows?

Type: research
Target: PyAutoArray
Repos:
- PyAutoArray
- PyAutoFit
- autolens_workspace_test
Difficulty: too-large
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: glance
Witness: a results note in PyAutoArray (or the Mind completion record) gives, for at least one simulated lens and the COWLS case below, the count of failed Sibson rows by cause (cavity cap, neighbour cap, degenerate) over prior draws and over posterior samples, compares the NaN response with at least one alternative on evidence at good solutions and on wall time, and states a keep-or-change recommendation the human signs off; if the behaviour changes, a test pins the new response identically on the NumPy, numba and JAX paths.
Review-minutes: 3
Unattended: needs-slicing
Lane: wsl-data

> Partly answered 2026-11-28 by `complete/2026/11/delaunaynn-barycentric-fallback.md` (PyAutoArray#722,
> merged): question 2 (per-row barycentric fallback replaces NaN), question 5 (SuperLU guard) and the
> SIGSEGV cause. Questions 3 (early exit) and 4 (what the sampler sees) remain open.

Filed at the human's request on 2026-11-28, from the science project `cowls_diana_v2`
(`~/Science/Science/active/cowls_diana_v2`, Cortex key `cowls_diana_v2`), RAL job 417195.
This is an investigation: it ends in a recommendation, and any change to @PyAutoArray follows as
its own task.

## The human's words

> investigate is the NaN behaviour of the DelaunayNN is optimal or should be changed

## Background

- `al.mesh.DelaunayNN` interpolates with Sibson natural-neighbour weights
  (`autoarray/inversion/mesh/interpolator/sibson.py`, numba body
  `autoarray/inversion/mesh/interpolator/_sibson_numba.py`). The tables have a fixed shape:
  `SIBSON_MAX_CAVITY_TRIANGLES = 32` and `SIBSON_MAX_NEIGHBORS = 32`, chosen from an audit of 101
  traced Hilbert meshes whose maxima were 25 cavity triangles and 27 neighbours
  (`autolens_workspace_test/scripts/misc/jax_assertions/delaunay_nn_caps.py`).
- A row that overflows either cap, or is degenerate (interior collinear edge, a clearly negative
  area, a non-finite or zero total), has **every weight set to NaN**
  (`_sibson_numba.py:328-339`; reference `_sibson_single_from_tables`). This was introduced by
  PyAutoArray#629 / PR #637 (merged 2026-10-17, Mind `complete/2026/10/delaunaynn-wide-row-overhead.md`):
  "a failed row now yields NaN evidence instead of a finite, wrong one".
- The NaN then runs through the whole likelihood: mapping tables, curvature matrix, regularization
  matrix, both log determinants. `af.Fitness` turns a NaN figure of merit into
  `resample_figure_of_merit`, so the sampler rejects the point.

## What was measured (2026-11-28, laptop, PyAutoArray main 67e7ee4d, numba sparse, 4 cores)

Case: `mass_total[1]` of `cowls_diana_v2/scripts/slam.py` on COSJ100018+022138 (JWST F277W,
0.06"/pixel, 3.0" circular mask, 7825 image pixels, 33616 sub-pixels, 1250-point HilbertSNR mesh
+ 30 edge points, `AdaptSplit`). The model is `PowerLaw` + `ExternalShear` with the default broad
priors (Einstein radius uniform 0-8", against 0.37" fitted). The data are restricted COWLS data:
do not copy them out of the project.

- **Prior draws.** Of 443 seeded draws from the prior: 283 (64%) returned a NaN log likelihood,
  72 (16%) raised `FitException` (positions threshold), 88 (20%) were finite, and every finite
  one was below -1.1e7. The prior median itself is NaN.
- **A few rows poison the fit.** At the prior median, 107 of 33616 rows are flagged `overflow` and
  96 `degenerate` (split points: 49 and 44 of 5120); `cavity_sizes` reaches the cap of 32. With
  only the Einstein radius moved to 4.0" from the Pix1 solution: 253 overflow, 176 degenerate. At
  the Pix1 solution (slope 2): none; cavity size at most 12, neighbours at most 14.
- **NaN propagation.** At the prior median the curvature matrix has 1.40e6 NaN entries of 1.90e6,
  the regularization matrix 41152, the data vector 671 of 1380.
- **Cost.** A NaN evaluation took 10.6 s on average against 17.0 s for a finite one (4 workers on
  a loaded laptop; a normal evaluation is about 1.3 s on RAL), so a rejected point still pays for
  most of the likelihood.
- **A NaN matrix has killed a worker inside SuperLU (added 2026-11-28, after filing).** The full
  local scan of 1500 seeded prior draws (919 NaN, 341 finite, 239 `FitException`) lost one worker:
  exit code -6, glibc `free(): invalid pointer`, and the faulthandler stack ends in
  `scipy.sparse.linalg.splu` called by `inversion_util.log_det_sparse_spd_from`
  (`inversion_util.py:951`) from `log_det_regularization_matrix_term`. The matrix it was given has
  13194 NaN entries (1279 x 1279). It is intermittent: the same parameter vector in a fresh process
  is rejected cleanly ("Factor is exactly singular"), as are 1800 repeat calls on the saved matrix
  and 1200 synthetic NaN matrices. SciPy 1.17.1, numba 0.68.1 and NumPy 2.5.4 on both the laptop and
  RAL.
- **Not established.** RAL task 417195_5 died with a Nautilus worker SIGSEGV (exit code -11, no
  stack) about 450 calls into this search, after the same workers had run `light[1]` for six
  hours; the sister lens COSJ100140+020632 completed the same search. That is consistent with the
  local death but not shown to be the same failure. Nor is it known whether the bad pointer is
  SuperLU's own or the trace of an earlier out-of-bounds write elsewhere.

Scripts and outputs: `~/Science/Science/scratch/cowls_diana_v2_segv_417195/` (`README.md`
lists them: `nan_probe.py` prints the counts above, `segv_scan.py` is the prior-draw scan with the
crash stack and vector, `crash_vector_regularization_matrix.npy` the matrix SuperLU was given).

## Questions to answer

1. **Which failure is it, and where?** Over prior draws and over posterior samples, how many rows
   fail by cavity cap, by neighbour cap and by degeneracy? Do any fail near good solutions, on
   this case and on a simulated lens (`~/Science/Science/simulators`), including with split
   points? The caps were sized on traced meshes at sensible mass models; here the source-plane
   mesh is folded.
2. **Is a NaN for the whole likelihood the best response?** Compare with per-row fallbacks (e.g.
   the nearest-vertex row already used outside the mesh, or the Delaunay barycentric weights) and
   with larger caps. PR #637 chose NaN because a silently wrong finite evidence is worse; say
   whether a fallback can bias the evidence where it matters, i.e. near good solutions.
3. **Can a failed fit stop early?** The failure is known once the mapping tables are built. Can
   the likelihood return the rejection there, before the curvature matrix, the NNLS solve and the
   log determinants, on the NumPy, numba and JAX paths (JAX needs a fixed graph)?
4. **What does the sampler see?** With most of the prior volume rejected at one flat value, what
   happens to Nautilus's bounds and efficiency, and to gradient-based searches under JAX (NaN
   gradients)? Is a large finite penalty that still slopes towards good models better?
5. **Is NaN safe downstream?** List every native routine a NaN matrix reaches on each path
   (SuperLU, LAPACK Cholesky, the numba NNLS and sparse operators) and confirm each rejects it
   cleanly, never by undefined behaviour.

## Out of scope

- Changing the priors of `mass_total[1]` in science pipelines (a project decision).
- Further DelaunayNN speed-up for valid rows (filed separately after PR #637).

<!-- formalised by the Intake (Conception) Agent on 2026-11-28 from file:/tmp/claude-1000/-home-jammy-Science/d1951ad1-7999-4dea-bd21-2fce226b4228/scratchpad/intake_delaunaynn_nan.md -->
