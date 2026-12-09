# Time Pandora's image-plane likelihood at a model where every family's certified solve completes

Type: feature
Target: autolens_profiling
Repos:
- autolens_profiling
Themes:
- cluster
- profiling
- point-source
Difficulty: medium
Autonomy: supervised
Priority: high
Status: formalised
Consequence: judge
Witness: an autolens_profiling PR adds a Pandora (Abell 2744) image-plane CPU row in which every family's `CertifiedPointSolver` solve completes inside JIT, the JAX log L is finite and its absolute difference from NumPy is recorded; the README states which model or solver setting made the solve complete
Review-minutes: 20
Unattended: never
Lane: local-dev
Epic: cluster-usability
Phase: 3.6
Filed: 2026-12-09

## Why

Phase 3.5 (autolens_profiling#550, record `complete/2026/12/cluster-pandora-profiling.md`) profiled Pandora at the gallery starting model. Families `point_3` and `point_4` leave "2 unresolved final cells" in the first certified solve. The eager NumPy path re-solves with `fallback()` and certifies both families, but the solver cannot fall back inside JIT, so the JAX likelihood returns NaN. The committed image-plane row (378.9 ms median) is therefore diagnostic only. The author ruled on 2026-12-09 to merge it as diagnostic and time it properly later.

## Decide in the plan (the author's call)

- **A better model:** time at a model where every solve completes, such as a short fit's maximum-likelihood instance or a documented reference fit, or
- **Different solver settings:** use solver settings that certify `point_3` and `point_4` inside JIT, recording the cost of the change.

Do not use `results/cluster/image_plane/point_solver/data/pandora/pandora_maxlike_tracer.json` unless its provenance is established first.

## Rules

- Plan first. Laptop CPU only.
- Merging and closing the issue stay with the human.
