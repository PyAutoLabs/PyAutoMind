## Summary

Added a certified point-solver option to the autolens_profiling point and cluster image-plane cells and profiled it on CPU and A100. The cluster cell's canonical solver is now `CertifiedPointSolver`, because the triangle solver finds only 4 of 5 images for viz_cluster point_0: it misses (10.36, 8.15), mu -0.89, which sits beside a member galaxy. The point cell stays on the triangle solver, which finds 4 of 4. The certified solver's compiled likelihood costs about 3x the triangle solver's, a cost the cell records. The work also found that every point fit repeated its solve, fixed in PyAutoLens#912.

## PRs
- autolens_profiling#546: certified solver option and profiling results (merged 75634ef55)
- autolens_profiling#547: cluster canonical switched to certified; stale-cell rule (merged eb70219ea)

## Follow-ups
- Phase 2 of PyAutoLens#909 (fit wiring + PyAutoFit rescue hook, PyAutoFit#1824) is being built in feature/certified-solver-wiring.

## Original prompt

# Certified solver as a solver option in the point and cluster image-plane profiling cells

Type: feature
Target: autolens_profiling
Repos:
- @autolens_profiling
Themes:
- profiling
- point-source
Difficulty: medium
Priority: high
Status: draft
Autonomy: safe
Consequence: judge
Epic: cluster-pointsolver-speed
Related: PyAutoLens#909, PyAutoLens#910, PyAutoLens#911
Filed: 2026-12-06 (human approval in chat 2026-12-06, part B question 5 of
Science/scratch/certified_phase2_handoff_2026-12-04/REVIEWED_PLAN.md)

## Request (verbatim from the approved plan)

"Add the certified solver as a solver option to autolens_profiling `likelihood_runtime` /
`likelihood_breakdown` (point_source_image and cluster/image_plane), emitting the `profiling-summary` contract".

## Brief (Science/scratch/certified_phase2_handoff_2026-12-04/BRIEF_profiling_certified.md)

- `al.CertifiedPointSolver` is on PyAutoLens `origin/main` (`0e405271`, PyAutoLens#910); run against an export of
  `origin/main` and record the PyAutoLens commit in every result.
- Add a solver choice (triangle `PointSolver`, the default, vs `CertifiedPointSolver`) to the point_source_image and
  cluster/image_plane `likelihood_runtime` / `likelihood_breakdown` paths (cluster via
  `scripts/misc/likelihood_breakdown/cluster_standard.py`), following `_profile_cli` conventions, keeping the
  `profiling-summary` contract valid. The certified solver needs x64 and one lens plane: say which cells it cannot
  run rather than forcing them.
- Run the cells on the laptop CPU (pilot scale, relative numbers) and on RAL (CPU on `ral`, A100 on `gpu` with
  `--gres=gpu:1`, one GPU job at a time). Rows: triangle vs certified, on `main` and on the point-fit caching branch
  (PyAutoLens#911) when its PR is open.
- Repo checks, then `/ship_workspace` to PR-open with the before/after table in the PR body.
