# Cluster PointSolver: find the setup that recovers every image on all four clusters at the lowest cost (research)

Type: research
Target: autolens_profiling
Repos:
- autolens_profiling
- @PyAutoLens
Themes:
- cluster
- point-source
- profiling
Difficulty: large
Autonomy: supervised
Priority: high
Status: formalised
Consequence: judge
Epic: cluster-pointsolver-speed
Related: autolens_workspace#704 (cluster solver grid set to 0.1″), autolens_profiling#439/#440 (record `complete/2026/10/cluster-pointsolver-starting-grid.md`), `draft/research/autolens/point_solver_root_refinement.md`, `draft/feature/autolens_workspace/cluster_point_solver_validation_check.md`
Filed: 2026-11-28
Lane: local-dev

## Why

On 2026-11-28 the human set every workspace cluster `PointSolver` starting grid to 0.1″ (autolens_workspace#704). That replaces the 2026-10-23 decision to keep 1.0″ with a validation check. The human asked for this research next, at high priority, to find a setup that is both complete and affordable.

The #704 measurements (Science scratch `cluster_solver_grid_2026-11-28/README.md`, worker scripts and JSON alongside) checked Simple, Pandora (Abell 2744), MACS J0416 and SMACS 0723. Each was checked at 1″, 0.5″, 0.25″ and 0.2″ against a 0.1″ reference:

- No scale coarser than 0.1″ recovers every image the reference finds on all four. MACS J0416 (64 of 88 families, published 222-component model) still misses 4 images at 0.25″ and 3 at 0.2″.
- Recovery is not monotonic in scale. 0.2″ misses images that 0.25″ finds, on Pandora and MACS J0416.
- The missed images are low-magnification images (|μ| ≈ 0.2–0.9) or tight pairs beside member galaxies.
- At 0.1″, cost per solve is 24× the 1″ grid on Simple (JAX) and 166× on MACS J0416 (NumPy, 349 s per family). JAX compiles of the 149- and 222-profile models took over 6 minutes per scale on the laptop.
- Pandora's quick source-plane fit with the one-halo `start_here` model recovers only 3 of 24 observed images. So Pandora currently supports only the reference-match check, not the observed-image check.

## Questions

1. **Which setups to compare?** At least:
   - a fixed 0.1″ grid (the current default);
   - a coarse grid with several offset lattices (for example 0.25″ with 2–4 sub-pixel shifts);
   - a coarse grid plus local refinement around critical curves and member cores;
   - a coarse grid plus a fine re-solve around images the observed positions say are missing (the validation-check draft's idea);
   - root refinement (the root-refinement research draft).
2. **Completeness:** for each setup, on all four clusters, does it recover every observed image and every image a 0.05″ reference finds? Report misses per family.
3. **Cost:** JAX FP64 synchronised warm median per solve, on the laptop CPU and on an A100 (a RAL array for the many-profile clusters, per `policy/hpc_ral.md`), plus compile time.
4. **Recommendation:** which single setup should the workspace and the library default to? Does it belong in PyAutoLens (a solver feature) or in workspace settings?

## Evidence to build first

- A pinned reference model for each cluster. Pandora needs a better model than the one-halo quick fit (multi-halo, or the published Bergamini et al. 2023 model), so the observed-image check means something there.
- The #704 worker's `grid_lib.py` has a lens-plane deflection cache that is exact for a single lens plane and makes fine NumPy grids feasible. Promote it, or its idea, into the profiling harness.

## Rules

- Plan first. Pilot locally; anything multi-hour goes to a RAL array, never the laptop.
- Do not change the 0.1″ workspace default until this research recommends a replacement and the human approves it.
- Merge and issue close stay human.
