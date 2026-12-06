Every image-plane point fit in PyAutoLens now runs the point solver once per likelihood instead of up to six
times, and computes the solved source centre, the magnifications and the time delays once. Likelihoods are
unchanged.

- PR: PyAutoLabs/PyAutoLens#912 (merged 95493a69, 2026-12-06), issue PyAutoLabs/PyAutoLens#911.
- Mechanism: a private per-fit cache that JAX flattens to nothing, so no cached value crosses `jax.jit`.
- Witness: `test_autolens/point/fit/test_fit_caching.py` (solve, Hessian, solved-centre and time-delay counts;
  parity with origin/main 0e405271 on 11 configurations; a JAX subprocess check).
- NumPy, triangle solver, per likelihood: PairRepeatSolved 6 -> 1 solves, 13 -> 3 Hessians, 0.67 -> 0.14 s;
  PairAllSolved 2 -> 1 solves, 0.21 -> 0.13 s. JAX compile: PairRepeatSolved 29.0 -> 5.6 s; warm unchanged.
- CI note: the first CI run failed the exact parity comparison by 1e-14 to 8.5e-12 relative (CI's numpy/BLAS);
  on one machine origin/main and the branch were bit-identical with current library mains, so the test now
  compares at rel 1e-9.
- Found by the CertifiedPointSolver phase 2 review (PyAutoLens#909); Pulse's eager and compile numbers for point
  and cluster cells were inflated by the repeats (autolens_profiling#546 carries before/after rows).
- Parked follow-up (pre-existing, PyAutoArray): `AbstractFit` caches `log_likelihood` / `chi_squared` as pytree
  aux data, which leaks a tracer on a `jax.jit(fit_from)` round trip.

- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/912

## Original prompt

# Cache the expensive steps of every point fit (one solve per likelihood)

Type: refactor
Target: autolens
Repos:
- PyAutoLens
Themes:
- point-source
- cluster
- jax
- performance
Difficulty: small
Autonomy: safe
Priority: high
Status: formalised
Consequence: judge
Witness: a PyAutoLens test counts solver calls and Hessian calls per likelihood through `AnalysisPoint` and asserts one `solver.solve` per likelihood for every image-plane fit class (`FitPositionsImagePair`, `FitPositionsImagePairAll`, `FitPositionsImagePairAllSolved`, `FitPositionsImagePairRepeat`, `FitPositionsImagePairRepeatSolved`) and one solved-centre computation for every `*Solved` class; a parity test asserts the likelihood of every fit class (with fluxes and time delays) equals hard-coded `origin/main` values on the probe dataset/model of `review_probes/count_all_fits.py` (bit for bit on NumPy); a subprocess test shows a JAX batched `Fitness` gives the same likelihoods as NumPy and a fit returned from / passed into `jax.jit` carries no cache entries (no leaked tracers).
Review-minutes: 20
Unattended: ready
Lane: local-dev
Epic: cluster-pointsolver-speed
Related: PyAutoLens#909 (CertifiedPointSolver; phase 2 builds on the cached solve), `Science/scratch/certified_phase2_handoff_2026-12-04/REVIEWED_PLAN.md` (part A, "Every point fit repeats work")
Filed: 2026-12-06
Issued: 2026-12-06
Issue: https://github.com/PyAutoLabs/PyAutoLens/issues/911

Launched `--auto` by the human in chat on 2026-12-06 after reading `REVIEWED_PLAN.md`;
brief: `Science/scratch/certified_phase2_handoff_2026-12-04/BRIEF_point_fit_caching.md`.

## The defect (measured 2026-12-06, `review_probes/count_all_fits.py`, `triangle_jax.py`, `count_solves.py`)

No point fit in `autolens/point/fit/` caches anything; every property recomputes. Per NumPy likelihood through
`AnalysisPoint` with the triangle `PointSolver`:

| fit class | solves | Hessians | tracer deflection calls |
|---|---|---|---|
| `FitPositionsImagePair` | 1 | 1 | 67 |
| `FitPositionsImagePairAll` | 2 | 2 | 134 |
| `FitPositionsImagePairAllSolved` (AnalysisPoint default) | 2 | 4 | 186 |
| `FitPositionsImagePairRepeat` | 6 | 7 | 578 |
| `FitPositionsImagePairRepeatSolved` | 6 | 13 | 734 |
| `FitPositionsSourceSolved` | 0 | 3 | 76 |

Also: the `*Solved` mixin (`autolens/point/fit/solved.py`) recomputes `_beta_hat` / `source_plane_coordinate`
on every read; with a time-delay dataset, `tracer.time_delays_from` runs twice. JAX batched: warm cost unchanged for
the triangle solver (XLA merges copies) but compile 2-3 x longer; for `CertifiedPointSolver` the copies are only
partly merged (warm 10-24 % slower).

## What to do

Cache, once per fit instance: the solve (`model_data` in `positions/image/abstract.py`), the solved centre
(`solved.py`), the magnifications (`signed_magnifications_at_positions` and friends in `point/fit/abstract.py`,
and `PairRepeat`'s model-position magnifications in `unmatched_model_mask`), and the time-delay `model_data`.
Pick the mechanism the codebase already uses for fits (`autonerves.cached_property` in the imaging fits). Keep the
visualiser's `_plot_model_data` override working.

**JAX trap, check first:** the point fits are registered as pytrees (`AnalysisPoint._register_fit_point_pytrees`,
`no_flatten=(...)`). A cache entry stored on the instance during a trace holds tracers; if the pytree flatten walks
`__dict__`, the cache would become a child (or a leaked tracer if a fit object leaves the trace). Make sure cache
entries are excluded from flatten/unflatten and cannot leak, and test a fit returned from / passed through a jitted
function, plus the batched `Fitness` path (in a subprocess, as
`test_autolens/point/model/test_analysis_point_gradient_mode.py` does).

Behaviour-preserving: likelihoods identical (bit for bit on NumPy; to float64 round-off on JAX) to `origin/main`
for every fit class above, NumPy and JAX batched, both solvers (triangle `PointSolver`, `CertifiedPointSolver`).
No new public names expected; if one appears, say so (human `/prm` either way).

Report the before/after per-likelihood times (NumPy) and JAX compile + warm times from the probes in the PR body.
