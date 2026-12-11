- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/843
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/917

Phase 4b of the cluster usability epic. The author chose fix 1 of the 4b draft: compute the lensing Hessian once per critical-curve figure.

- **PyAutoGalaxy #843 (`364e95229`):** the NumPy eigenvalue maps take convergence and shear from one Hessian. A `LensCalc` keeps the last Hessian it computed on an evaluation grid, keyed on the grid's shape, pixel scales, origin and coordinate values. `_caustic_list_from` traces given critical curves to the source plane. The new plot helper `_critical_curves_and_caustics_from` uses one `LensCalc`. JAX paths are unchanged.
- **PyAutoLens #917 (`5ace3a37d`):** `_compute_critical_curve_lines` uses that helper.

Result: one `subplot_tracer` computes 2 Hessians instead of 11. Simple went from 245 s to 44 s, and Pandora (191 mass profiles) from 2183 s to 264 s. The cluster simulator went from 232 s to 71 s. Every array, curve, caustic, overlay line list and PNG is bit-identical, with 671 checks on Pandora. The cold Pandora tutorial fit now finishes in 1351 s, within the 30-minute cap. Part of that gain is a faster JAX compile (162 s against 324 s in 4a), which this change does not touch. The closing result figures still exceed the cap; seven are extrapolated at about 28 min.

Tests: PyAutoGalaxy 2828 passed and 3 skipped; PyAutoLens 1333 passed and 1 xfailed. Smoke: 5/5 affected workspaces passed on the branch code. There is no public API change. The `pending-release` labels were added after merge because shipping missed them.

Evidence: `Science/scratch/cluster_usability_timing/p4b/`. Next: phase 4c, `draft/feature/autolens/cluster_usability_p4c_script_timings_in_profiling.md`.

## Original prompt

# Make critical-curve figures fast for cluster lenses, then move the cluster run times into autolens_profiling

Type: feature
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
- PyAutoLens
- autolens_workspace_developer
- autolens_profiling
- PyAutoPulse
Themes:
- cluster
- profiling
- visualization
Difficulty: medium
Autonomy: supervised
Priority: high
Status: active
Consequence: judge
Witness: the same harness (`autolens_workspace_developer/cluster_tutorial_timing/`) reruns both cluster scripts after the fix; the simulator's `figures` stage and the tutorial's in-fit visualization drop by the measured factor; critical curves, caustics and every other output agree with the pre-fix run on the same inputs within a stated tolerance; the post-fix stage times are a tracked autolens_profiling entry shown on Pulse
Review-minutes: 30
Unattended: no (human chose fix 1 on 2026-12-10)
Lane: local-dev
Epic: cluster-usability
Phase: 4b
Filed: 2026-12-10
Issued: 2026-12-10
Issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/842

## Why

Phase 4a (autolens_workspace_developer#148, `cluster_tutorial_timing/README.md`) timed both cluster scripts
stage by stage on the laptop (i9-10885H, JAX on CPU, fp64). Both are slow for the same reason, and it is not
the modelling:

- **simulator.py (Simple):** 180 to 210 s in total. `figures` takes 150 to 172 s (80%), almost all in the
  critical-curve overlay of one `aplt.subplot_tracer` call.
- **start_here.py (Pandora):** the fit takes 1,089 s when resumed from a converged checkpoint, and more than
  30 minutes cold. Nautilus needs only 7,800 likelihood calls, about 2 s of compute. Inside the fit, 42
  Hessian calls for critical curves take 457 s (42%), quick updates take 82 to 101 s each, and the JAX
  compile takes about 300 s. The script's closing result figures did not finish. One `subplot_tracer` on
  Pandora completed 4 Hessians in 715 s, at 133 to 180 s each. Extrapolated, the seven figures would take
  about 3.5 hours.

The cProfile chain is the same in both scripts:

1. `_compute_critical_curve_lines` (PyAutoLens `lens/plot/critical_curves.py`) calls `_critical_curves_from`
   and `_caustics_from` (PyAutoGalaxy `util/plot_utils.py`).
2. These call the tangential curve, the radial area check, the radial curve and both caustics. Each
   recomputes `tangential_eigen_value_from` or `radial_eigen_value_from` (PyAutoGalaxy `operate/lens_calc.py`).
3. Each eigenvalue map calls `convergence_2d_via_hessian_from` and `shear_yx_2d_via_hessian_from`, and each
   of those recomputes `hessian_from` from scratch: **10 Hessians where 1 would do**, plus 1 for magnification.
4. `hessian_from` on the NumPy path is adaptive Richardson finite differences: about 6 passes, with 4
   multi-plane traces each, through every mass profile.
5. The `evaluation_grid` decorator resamples to 0.05" per pixel, capped at `max_evaluation_grid_size` = 1000,
   so every Hessian is on 10^6 points. For Pandora that is 191 mass profiles and six source planes.

## Candidate fixes (the human picks one or more)

1. **Compute the Hessian once per figure (recommended first).** In `LensCalc`, derive convergence and shear
   from one `hessian_from` call inside `tangential_eigen_value_from` and `radial_eigen_value_from`. Reuse the
   Hessian, or the eigenvalue maps, across the tangential and radial curves, the area check and the caustics
   on the same evaluation grid, for example by memoizing on the `LensCalc` instance keyed by grid identity.
   Lands in PyAutoGalaxy (`operate/lens_calc.py`, `util/plot_utils.py`). Expected: 11 Hessians become 1 or 2
   per `subplot_tracer`. Simulator figures fall from about 150 s to about 20 to 30 s, and Pandora figures by
   a similar factor. No change to any number: it is the same arithmetic, done once.
2. **Use the exact JAX Hessian for plot overlays.** Use `hessian_from(xp=jnp)` (`jax.jacfwd`, vectorised)
   on the evaluation grid in place of adaptive finite differences. Lands in PyAutoGalaxy. One compiled pass
   replaces about 6 x 4 traces, but it adds a compile per model shape, and the curves change slightly: exact
   derivatives against converged finite differences. This needs a tolerance agreed in advance.
3. **Smaller evaluation grid for cluster-scale figures.** Lower `max_evaluation_grid_size` for plotting, or
   scale it to the field and the number of profiles, so a 120" cluster field is not drawn on 10^6 points.
   This is a config or decorator change (PyAutoGalaxy `operate/lens_calc.py`, or the workspace
   `config/general.yaml`). It is cheap and multiplies with fix 1, but it lowers curve resolution, so the
   output check must bound the curve shift.
4. **(Separate, larger) Cut the likelihood's JAX compile.** The compile takes about 300 s per process, and
   the persistent cache did not help: JAX reports "traced, lowered and compiled in 296.1 s". A cProfile of
   the first 600 s of the fit shows the cost is Python-side tracing: 472 s in `vmap` tracing, with 639,593
   `pjit._infer_params` calls and 456 s of `pjit` cache misses under `deflections_between_planes_from`.
   Many small jitted per-profile functions are re-traced inside the outer trace. Options include vectorising the scaling-tier
   members (one stacked dPIE evaluation in place of 188 Python-level profiles) or sharing one jitted
   per-dataset likelihood across the factor graph. This lands in PyAutoGalaxy, PyAutoLens and PyAutoFit, and
   is probably its own phase.
5. **(Small) `af.ModelPlotter(model).figure()`** takes 38 to 48 s for the 198-galaxy model. Collapsing the
   188 identical scaling members into one block would fix it. Lands in PyAutoFit (`model_figure/`).

Fixes 1 and 3 together address the largest measured stage in both scripts. Fix 4 is the next largest
in-fit cost once visualization is fast.

## What to do

1. Plan first (start_dev). Post the chosen fix on the issue before any edit.
2. Before the fix, record reference outputs on fixed inputs with the 4a harness and the library mains at
   the 4a commits:
   - from the Simple tracer (`dataset/cluster/simple/tracer.json`) and the Pandora max-likelihood tracer
     (from a completed `start_here` fit), the tangential and radial critical curves and caustics, the
     eigenvalue and magnification maps from `LensCalc` on the plotting grids, and the `subplot_tracer` PNGs;
   - the simulator's CSV and JSON outputs (CSVs byte-identical, JSONs equal after parsing, which is the 4a
     baseline). The FITS files differ on every run because `noise_seed=-1`, so compare them only through a
     fixed-seed library call, not the script.
3. Make the fix in the chosen library repo, library first.
4. **Same-inputs comparison.** Rerun step 2 after the fix:
   - Fix 1: every array is identical to the last bit.
   - Fixes 2 and 3: curves agree within a stated distance (for example, the maximum distance from each
     post-fix curve point to the pre-fix curve is under one evaluation-grid pixel), and the image counts
     and magnifications at the multiple images are unchanged.
   - The tutorial's samples and max-likelihood model are unchanged for a fixed Nautilus seed, since the
     likelihood is not touched.
5. Rerun `time_cluster_scripts.py` (simulator cold and cached; tutorial cold to completion, now within the
   30-minute cap if the fix works) and report the before and after tables in the 4a README.
6. **Move the run times into autolens_profiling and Pulse.** This follows the human's decision of
   2026-11-26: "with fast run times once sorted then in autolens_profiling". Add a tracked cluster-scripts
   entry (simulator stages, tutorial stages, and in-fit visualization against compile against sampling) in
   autolens_profiling's results format, so it publishes through the `profiling-summary` contract that
   PyAutoPulse ingests. Then retire or point the developer harness at it.
7. Ship library first, then the workspace, autolens_profiling and Pulse. Update the epic ledger
   (`draft/feature/autolens/cluster_usability.md`, item 4).

## Rules

- No edits to the autolens_workspace cluster scripts unless the chosen fix needs it and the human agrees.
  The fix belongs in the libraries, so every cluster user gets it.
- No multi-hour laptop runs. Keep the 30-minute cap; RAL only with the human's OK.
- Merge and issue close stay human.
