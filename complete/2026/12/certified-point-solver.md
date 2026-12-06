## Summary

Ported the point_solver_robust certified image finder into PyAutoLens as `CertifiedPointSolver`. It certifies every image and raises a flag instead of silently missing one. Point fits now carry that flag: a flagged solve gives a NaN likelihood, which any search resamples. Host-side searches (Nautilus batched, emcee, dynesty and other scalar searches) can instead rescue the row through PyAutoFit's new `Analysis.fallback_analysis()` hook. The autolens_workspace cluster scripts now use the certified solver: the triangle solver loses real cluster images, such as viz_cluster point_0's fifth image beside a member galaxy. Comparison with Lenstool, glafic and lenstronomy found every image those codes lose to be real, lost to their search grids (point_solver_robust results/external/WHY_LOST.md).

## PRs
- PyAutoLabs/PyAutoLens#910: phase 1, `CertifiedPointSolver`.
- PyAutoLabs/PyAutoFit#1825: the fallback-analysis rescue hook (issue PyAutoLabs/PyAutoFit#1824).
- PyAutoLabs/PyAutoLens#913: phase 2, point fits carry the flag; repair off by default; 256 slots above 45 elliptical dPIEs.
- PyAutoLabs/PyAutoLens#914: lattice keeps full size under PYAUTO_SMALL_DATASETS (found by the phase 3 smoke).
- PyAutoLabs/autolens_workspace#735: phase 3, cluster scripts.

- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1825
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/913
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/910
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/914

## Follow-ups
- Factor-graph fits (all workspace cluster scripts) have no `fallback_analysis`, so they resample and never rescue: draft/feature/autofit/factor_graph_fallback_analysis.md.
- Rename to `PointSolver` once PowerLaw and multi-plane are covered: draft/refactor/autolens/certified_solver_rename_to_point_solver.md.

## Original prompt

# Certified point solver: port the point_solver_robust solver into PyAutoLens as an opt-in solver

Type: feature
Target: autolens
Repos:
- PyAutoLens
- autolens_workspace
Themes:
- cluster
- point-source
- jax
Difficulty: large
Autonomy: supervised
Priority: high
Status: formalised
Consequence: judge
Witness: in a clean PyAutoLens checkout, `al.CertifiedPointSolver` on the committed regression problems (galaxy SIE + shear, a 12-member spherical dPIE + NFW cluster, a 47-member elliptical dPIE cluster, an elliptical NFW + elliptical dPIE cluster) returns every oracle image with |mu| > 0.1 in the field to 1e-6", no extra image, the same flag as the project's frozen run, and the compiled-path kernel-error test passes on the library's own jit path.
Review-minutes: 45
Unattended: never
Epic: cluster-pointsolver-speed
Related: `complete/2026/12/point-solver-evidence.md` (the evidence this port cites), `draft/bug/autolens/pointsolver_for_grid_does_not_search_the.md`, PyAutoPulse `tasks/cluster_pointsolver_speed.md`
Filed: 2026-12-03
Issued: 2026-12-03
Issue: https://github.com/PyAutoLabs/PyAutoLens/issues/909
Lane: local-dev

## Request (human, 2026-12-03, verbatim)

"Start the port now" — after "Is there a task left or are we ready to move all the stuff into the source code and wrap up this epic?". The final RAL validation run (`ral1`, jobs 419804 and 419932, against PyAutoGalaxy 67fcc7fc) and the CPU and A100 timing jobs are still running; the port starts in parallel and must not merge before they are judged.

## Why

The triangle `PointSolver` loses images on cluster lenses without saying so. The research project `Science/development/point_solver_robust` (2026-11-28 to 2026-12-03) built a certified JAX solver that has lost no image on 43 test sets (oracle-scored, planted checks, two independent adversarial reviews) and raises a flag when it cannot certify a solve. This is milestone 1 of the epic: robust cluster point-solver defaults for the PyAutoLens II paper. Multi-plane is out of scope.

## Source

`~/Science/Science/development/point_solver_robust/` — read `wiki/project/state.md` (the checked record: "Recommended cluster default", the review-2 items marked "for the port") first.

- `scripts/solver_certified_jax.py` (2,300 lines: lattice, per-family kernels "backend B", bounds, search, singular/core cuts, faint classes, Newton finish, repair, slot rule R7, flags).
- `scripts/bounds.py`, `bounds_elliptical.py`, `pie_elliptical.py`, `nfw_elliptical.py`, `nfw_elliptical_jac.py`, `nfw_elliptical_bounds.py`, `solver_proto.py` (lattice).
- Bound tables: `results/certified_jax_tables.npz`, `results/elliptical_tables.npz`, `results/elliptical_nfw/nfw_tables.npz` (about 20 MB compressed; 8 and 23 minutes to build).
- Frozen setting `K128_s0.01_ck_sr4_mf0.1_p5_pc_kc_fc_co_slR7_rp4-4-6-20`, fallback `K256_s0.0025_ck_sr4_mf0.1_p5_pc_kc_fc_co_slR7B`.
- Tests to carry: `test_bounds_jax.py`, `test_cut_jax.py`, `test_faint_jax.py`, `test_nfw_kernel_compiled.py`.

## Owed in the port (from the project record)

- Screen Newton points that land on an NFW centre (review 2, R1).
- One refusal behaviour for q < 0.2 for both the elliptical dPIE (static today) and the elliptical NFW (traced today).
- Re-measure the kernel-error allowance (`NOISE_FACTOR`) on the library's compile path.
- The member-centre test and the faint classes need the solver's own stacked kernels; with the library's deflections as backend they switch off silently, so the port carries its own kernels and converts library profiles to them (refusing anything it does not cover).

## Out of scope

Multi-plane; `PowerLaw`; replacing `PointSolver` as the default (galaxy scale stays on the triangle solver); the evidence move (its own task).

## Decisions (human, 2026-12-03)

- Plan approved (three phases: PyAutoLens solver, PyAutoLens wiring, autolens_workspace cluster scripts); merge mode human /prm.
- "tables in package": the three bound tables ship inside PyAutoLens as compressed package data (~20 MB), no download on first use.
- Name (human: "Yes, rename later"): `CertifiedPointSolver` now. Once it covers `PowerLaw` and multi-plane it takes the name
  `PointSolver` and becomes the default; the triangle solver becomes `TrianglePointSolver`. That rename is its own phase of the
  epic, filed after this task.

## Phase 2 (2026-12-06)

Approved in chat 2026-12-06 ("Prm and yes build phase 2 with that plan"), --auto, effective level supervised, merge mode human /prm. Spec: `Science/scratch/certified_phase2_handoff_2026-12-04/REVIEWED_PLAN.md` part C. Repos: PyAutoFit (hook, issue PyAutoFit#1824, ships first) and PyAutoLens (wiring, #909). Branch `feature/certified-solver-wiring`, worktree `~/Code/PyAutoLabs-wt/certified-solver-wiring`.
