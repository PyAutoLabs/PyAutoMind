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
