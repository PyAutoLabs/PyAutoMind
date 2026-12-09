## Summary

Phase 3.6 of the cluster-usability epic. In phase 3.5 (autolens_profiling#550) Pandora's image-plane row was diagnostic only: at the gallery starting model, the default `CertifiedPointSolver` left `point_3` and `point_4` unresolved, and `fallback()` cannot run inside JIT. On 2026-12-09 the author chose to use the fallback's settings as the main solver inside JIT.

The cluster image-plane cell now takes `--certified-settings {default,fallback}`. The `fallback` value calls the library's `.fallback()`: stop scale ÷ 4, slot rule R7B, repair off.

Results, on the laptop CPU with JAX FP64:
- **Pandora:** every family's solve completes inside JIT. The warm median is 772.85 ms (p10–p90 642.93–943.34 ms), and the JAX and NumPy log L differ by 2.4e-8. The solver finds 27 images for 24 observed.
- **Simple:** 7 of 7 images, 39.99 ms. In back-to-back control runs the fallback settings cost 1.3–1.9× the default.

## PRs
- PyAutoLabs/autolens_profiling#552 (merged dbdb8e470)

## Original prompt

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
Status: issued
Consequence: judge
Witness: an autolens_profiling PR adds a Pandora (Abell 2744) image-plane CPU row in which every family's `CertifiedPointSolver` solve completes inside JIT, the JAX log L is finite and its absolute difference from NumPy is recorded; the README states which model or solver setting made the solve complete
Review-minutes: 20
Unattended: never
Lane: local-dev
Epic: cluster-usability
Phase: 3.6
Filed: 2026-12-09
Issued: 2026-12-09
Issue: https://github.com/PyAutoLabs/autolens_profiling/issues/551

## Why

Phase 3.5 (autolens_profiling#550, record `complete/2026/12/cluster-pandora-profiling.md`) profiled Pandora at the gallery starting model. Families `point_3` and `point_4` leave "2 unresolved final cells" in the first certified solve. The eager NumPy path re-solves with `fallback()` and certifies both families, but the solver cannot fall back inside JIT, so the JAX likelihood returns NaN. The committed image-plane row (378.9 ms median) is therefore diagnostic only. The author ruled on 2026-12-09 to merge it as diagnostic and time it properly later.

## The author's decision (2026-12-09)

> Fallback settings in JIT

Use the fallback solver's settings as the primary solver inside JIT: `CertifiedPointSolver` with `stop_scale / 4`, `slot_rule="R7B"`, `repair=False`, the same field, scale and magnification threshold. Also time Simple with these settings to state the cost against the default (45.66 ms). The options considered were:

- **A better model:** time at a model where every solve completes, such as a short fit's maximum-likelihood instance or a documented reference fit, or
- **Different solver settings:** use solver settings that certify `point_3` and `point_4` inside JIT, recording the cost of the change.

Do not use `results/cluster/image_plane/point_solver/data/pandora/pandora_maxlike_tracer.json` unless its provenance is established first.

## Rules

- Plan first. Laptop CPU only.
- Merging and closing the issue stay with the human.
