# Visualization Hessian reuse and NumPy point visualization (cluster usability 4d)

- Issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/844
- PRs:
  - https://github.com/PyAutoLabs/PyAutoGalaxy/pull/846 (merged 2026-12-11, `0f729cf95`): Part A, a content-keyed `LensCalc.hessian_from` cache
  - https://github.com/PyAutoLabs/PyAutoLens/pull/919 (merged 2026-12-11, `8d8a2c0fa`): Part B, `AnalysisPoint.fit_for_visualization` with `xp=np`, plus the conftest cache clear
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/846
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/919
- Epic: cluster-usability, phase 4d. Built under the human's development-only Heart RED override (2026-12-11).

## Why
On RAL CPU, one cached Pandora tutorial run made 75 `hessian_from` calls costing 1191 s, and 31 of them repeated a calculation already done. Of the 75, 63 were eager, un-jitted JAX Hessians at a source's observed positions, about 9 s each, almost all of it tracing. The trace is in `Science/scratch/cluster_usability_timing/p4d/hessian_call_sites.md`.

## What shipped
- **Part A:** a least-recently-used cache, at most 64 entries and 128 MB. The key is an exact content fingerprint of the deflection object, the `LensCalc` configuration, the grid and `xp`. JAX tracers are bypassed and NumPy results are returned as copies. Every array and figure on Pandora's best fit is bit-identical.
- **Part B:** NumPy Hessians for point visualization: `visualize`, `visualize_combined` and quick updates. The search likelihood is unchanged. Hessians change by at most 1e-11 absolute and likelihoods by at most 2.7e-11 relative; figures are byte-identical. It missed the plan's 1e-10-per-element relative threshold only on near-zero components.

## Results (laptop)
- Replay: real Hessian computations went from 49 to 9.
- Cold tutorial run: complete inside the 30-minute cap for the first time, in 1784 s. The fit took 1123 s (1592 s before), the result figures 629 s, `hessian_from` 365 s (839 s before) and `visualize_combined` 17 s (148 s before).

## Left open
- About 205 s of eager JAX Hessian calls remain on the likelihood path (`Nautilus.fit` and the latent-samples step).
- Part B's NumPy position solving for image-plane point fits is untested.
- The cache key ignores global config or monkeypatching changed mid-process.
- PyAutoLens#919's first CI run failed because it paired PyAutoLens main with PyAutoGalaxy's stale same-named branch. The rerun after #846 merged passed.

## Original prompt

---
type: feature
target: autolens
epic: cluster-usability
phase: 4d
issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/844
---

# Cluster usability 4d: stop visualization recomputing the same Hessians

## Why (evidence: `p4d/hessian_call_sites.md`)

On RAL CPU, one cached Pandora tutorial run makes 75 `LensCalc.hessian_from` calls costing 1191 s. There are two kinds:

- **At a source's observed positions (63 calls, about 580 s).** These are eager, un-jitted JAX `jacfwd` calls at 3 to 4 points: about 9 s each, almost all of it tracing a 7-plane, 198-galaxy deflection graph. They come from the point fit's `chi_squared_map` precision tensor (`jacobian_from`) and its `fit_per_image` magnification. That happens in every quick update during the fit (7 sources × 5 updates), again in the final `visualize`, and again in `visualize_combined`.
- **On the 1-million-point critical-curve grid (6 calls, about 602 s).** One in each post-fit `subplot_tracer`. All six draw the same tracer, but each figure builds a new `LensCalc`, so phase 4b's per-instance cache misses.

31 of the 75 calls repeat a calculation already done, about 700 s.

## Scope

**Part A (always): bit-identical reuse.** Every output stays bit-identical, as in 4b. One mechanism in PyAutoGalaxy `autogalaxy/operate/lens_calc.py`:

- A small least-recently-used cache of Hessians, keyed on content rather than on the `LensCalc` object. The key is:
  - every mass parameter and redshift of the mass object;
  - the `LensCalc` settings (multi-plane, `plane_j`);
  - the grid's shape, pixel scales, origin and a hash of its values;
  - the array backend (`xp`).
- It is used only when the inputs are concrete arrays. Inside `jax.jit` (the likelihood) it is always bypassed.
- It holds at most a few entries, because one 1-million-point Hessian is about 32 MB.

This removes repeats across the 6 `subplot_tracer` figures, between the jacobian and the magnification of one fit, and from `visualize` into `visualize_combined`. Expected saving on RAL: 31 calls, about 700 of 1191 s. If the content key can't be made exact, the fallback is narrower: share within a fit (PyAutoLens `_FitCache`), plus a cache keyed on the tracer object.

**Part B (your call): NumPy instead of eager JAX for visualization at positions.** The point visualizer already has a pattern for this: `AnalysisWeak.fit_for_visualization` uses `xp=np`. Using the NumPy finite-difference Hessian here turns the remaining 35-plus calls of about 9 s into about 0.3 s each. That takes about 320 s of quick-update cost out of the fit itself.

It is **not bit-identical**: Hessians differ by up to 4.5e-12, so printed chi-squared, likelihood and magnification values can change in their last digits. The PNGs are probably identical, which the worker will check. With Part B, the run would drop from about 1191 s to about 50 s of Hessians.

**Not in scope:**
- jitting the visualization Hessian (it may not be bit-identical, and the worker's harness couldn't trace it);
- a coarser critical-curve grid (it changes the curves);
- PyAutoFit (its tests are red on main; this phase doesn't touch it).

## Steps

1. Issue on PyAutoGalaxy, with the Heart override recorded. Mind prompt `cluster_usability_p4d_visualization_hessian_reuse.md`. Worktree with PyAutoGalaxy, plus PyAutoLens if Part B or the fallback needs it, on branch `feature/cluster-visualization-hessians`.
2. **Before any edit:** save reference outputs from main for the Pandora best fit:
   - the Hessians;
   - the `subplot_tracer` arrays and PNGs;
   - point-fit chi-squared and magnifications;
   - the `visualize` and `visualize_combined` PNGs, from the completed 4b fit with `force_visualize_overwrite`.
3. **Part A.** Then unit tests:
   - every parameter change misses the cache;
   - concrete inputs hit it;
   - traced JAX bypasses it;
   - the size limit holds;
   - outputs are bit-identical to the uncached path.
4. **Check after Part A:** every array is bit-identical and every PNG is byte-identical. Any difference stops the phase.
5. **Part B, if chosen,** as its own commit. Its check is a tolerance (Hessians and printed values within 1e-10 relative), and the PNG comparison is reported.
6. Run the PyAutoGalaxy and PyAutoLens test suites and the smoke tests for the affected workspaces.
7. **Timings:** the stub-recorder call count, before and after; then one laptop cached tutorial run with the 4c harness (30-minute cap). Optionally a fresh RAL row through the 4c submit script, so Pulse shows the gain.
8. Ship the PRs with the `pending-release` label. Merge mode is your `/prm`, PyAutoGalaxy first.

Decision (human, 2026-12-11): Parts A and B. Heart RED development override invoked.
