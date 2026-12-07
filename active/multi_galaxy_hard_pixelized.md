# Lensing use case: pixelized-source version of multi_galaxy_hard (autolens_profiling#540 follow-on)

Type: feature
Target: autolens_profiling
Repos:
- @autolens_profiling
- @autolens_inference
- @PyAutoPulse
- @PyAutoInsight
Themes:
- profiling
- samplers
Difficulty: medium
Priority: medium
Status: draft
Consequence: judge
Lane: any
Filed: 2026-12-04
Issued: 2026-12-04
Issue: https://github.com/PyAutoLabs/autolens_profiling/issues/544

## Request (verbatim)

Context
- autolens_profiling#540 set up multi_galaxy_hard/mge/hst: 3 lens galaxies plus 2 MGE sources at one
  redshift, N=40. It was profiled CPU vs A100 (autolens_profiling, tracked on PyAutoPulse) and run with
  Nautilus, af.NSS and GalileanNS (autolens_inference branch feature/multi-galaxy-hard-n40, tracked on
  PyAutoInsight). Read the #540 thread and the Mind row "multi-galaxy-hard-n40" before planning.
- This task does the same with a pixelized source, in two variants: Delaunay and rectangular. Both
  sources sit at the same redshift, so one pixelization in one source plane reconstructs both. The source
  parameters go, which leaves 3 lenses (light + mass) plus the mesh and regularization hyperparameters.
  N is well below 40. Report the exact N for each variant in the plan.

Goal
1. Fit the same simulated imaging as multi_galaxy_hard/mge/hst; don't re-simulate unless the plan gives
   a reason. Use the repo's existing <dataset>/<source model>/<instrument> naming, e.g.
   multi_galaxy_hard/delaunay/hst and multi_galaxy_hard/rectangular/hst. Check that PyAutoPulse already
   accepts these (Pulse#99 added the multi_galaxy_hard dataset type).
2. Profiling (autolens_profiling): repeat phase 2 for both variants, CPU (jax_cpu_dense_fp64, RAL CPU)
   vs A100, with the same per-call vmap and steady-state measurements. Catalogue regenerated, rows ingested
   into Pulse, `pyauto-pulse check --offline` passing (run with ~/venv/PyAuto313).
3. Inference (autolens_inference): run the same baseline set as phase 3/4 on both variants:
   - Nautilus n_live 150 and 500 (A100, plus numba CPU)
   - af.NSS baseline 500/50/5 (checkpoint_interval 20)
   - GalileanNS on A100 (Science/development/galilean_ns, as with galilean_ns_mgh40.py)
   Export the rows and validate them against PyAutoInsight.

Lessons from N=40 to carry over (don't relearn them)
- Use realistic priors (build_model_realistic) from day one. With library-default Einstein-radius priors,
  Nautilus n_live 150 converged to a wrong mode, and n_live 500 stalled.
- af.NSS is gradient-free. At high d, 5 slice steps is unreliable: there was 58 nat of log Z scatter
  across seeds, and finding the mode was a coin flip. Keep 500/50/5 as the baseline for comparability,
  and plan one higher-num_mcmc_steps leg as the log Z reference. Use the per-leg NSS settings and
  --resume flag from autolens_inference 3cc161c / 81cfda0.
- Judge every run on mode (max log L vs truth), not only on wall time.
- Check JAX/GPU support for the Delaunay and rectangular inversions before you book A100 time. Pilot
  locally, size the walltimes from the pilot, and use RAL arrays for anything long (no multi-hour laptop
  runs). Read Mind policy/hpc_ral.md first; CPU arrays go on --partition=ral only.

Delivery
- Library-first if any library change is needed, then workspace PRs: autolens_profiling, then
  autolens_inference. Pulse and Insight ingest after merge.
- Record progress on a new issue linked from #540, and a Mind row.

## Notes

- 2026-12-07: multi-galaxy-hard-n40 closed. Its Mind row is now the record complete/2026/12/multi-galaxy-hard-n40.md, and its inference PR is autolens_inference#78 (merged, 854e6f28). Read those where the request above says "the Mind row" and "autolens_inference branch feature/multi-galaxy-hard-n40". Nautilus does not scale to high N (human ruling 2026-12-07): at N=40 no Nautilus run recovered the truth.
