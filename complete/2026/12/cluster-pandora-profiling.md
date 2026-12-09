## Summary

Phase 3.5 of the cluster-usability epic profiled Pandora (Abell 2744), the intermediate tier, on the laptop CPU with JAX FP64.

- The shared cluster driver now takes `--instrument {simple,pandora}`.
- The new `pandora_cluster/` package pins the gallery inputs (autolens_visualization `017c8673`) by sha256 and copies the gallery's starting model: the CSV dPIE pair, the NFW halo and 188 members at sigma_ref 150 km/s.
- At that model, `point_6` reproduces the gallery's source-plane χ² of 14,234.79.

Results:

- **Pandora, source plane:** warm median 9.76 ms (p10–p90 7.62–15.34 ms); JAX and NumPy log L differ by 8.6e-8.
- **Pandora, image plane:** diagnostic only. At the starting model the certified solver leaves `point_3` and `point_4` unresolved. The NumPy fallback resolves both, but the JAX likelihood returns NaN, so its 378.9 ms median times that path. The author ruled 2026-12-09: merge as diagnostic.
- **Simple, image plane, re-timed with the certified solver:** 7 of 7 images, 45.66 ms. The triangle solver row (6 of 7 images, 8.92 ms) is kept for comparison.

## PRs
- PyAutoLabs/autolens_profiling#550 (merged 069a5e2fd)

## Follow-ups
- A real Pandora image-plane time: draft/feature/autolens/cluster_usability_p3_6_pandora_image_plane_timing.md

## Original prompt

# Profile the Pandora (Abell 2744) cluster likelihoods in autolens_profiling, as Simple was

Type: feature
Target: autolens_profiling
Repos:
- autolens_profiling
Themes:
- cluster
- profiling
Difficulty: medium
Autonomy: supervised
Priority: high
Status: issued
Consequence: judge
Witness: an autolens_profiling PR adds Pandora (Abell 2744) source-plane and image-plane CPU likelihood profiling beside `simple_cluster/`, with a README table of first-call-after-compile, warm median and p10–p90 per likelihood, the JAX–NumPy log L difference, and the observed vs predicted image count per family with the `CertifiedPointSolver` (the cluster cell's canonical solver since autolens_profiling#547); Simple's image-plane row is re-timed with that solver; Pulse contract and repo checks pass
Review-minutes: 20
Unattended: ready
Lane: local-dev
Epic: cluster-usability
Phase: 3.5
Filed: 2026-11-26
Issued: 2026-12-09
Issue: https://github.com/PyAutoLabs/autolens_profiling/issues/549
Reference-model: the autolens_visualization gallery starting configuration (CSV dPIE pair + NFW + 188 members, sigma_ref 150 km/s); human 2026-12-09

## Why

Ledger `draft/feature/autolens/cluster_usability.md`, item 5 ("Exercise real workloads in Pulse
and Insight"), for the second tier. Simple's CPU profiling is in autolens_profiling PR #537
(green, open). The human ruled on 2026-11-26 that Pandora profiling goes ahead of phase 4a
(slow-path timings).

## What to do

1. Plan first (start_dev): post the plan on the issue before any edit. PR #537 merged on
   2026-11-28; build on its layout, cache guard and pinned-fixture checks rather than copying.
2. Pin the Pandora (Abell 2744) inputs from autolens_visualization's reviewed gallery model, as
   #537 pinned Simple's, and validate the scaling catalogue with the consuming reader.
3. Profile both likelihoods on the local CPU (JAX FP64): first call after compile, warm median of
   ≥ 200 synchronised calls after 5 warm-ups, p10–p90, JAX–NumPy agreement, and a breakdown that
   reproduces the headline log L.
4. Use the `CertifiedPointSolver`, the cluster cell's canonical solver since autolens_profiling#547
   (amended 2026-12-09: phase 3.2's grid default is superseded by the certified solver,
   autolens_workspace#735). Record observed and predicted family sizes; an image-plane time from
   an incomplete solve is diagnostic only, as in #537. Re-time Simple's image-plane likelihood
   with the same solver.
5. Regenerate the dashboard, run the Pulse contract and repo checks, and ship to an open PR.

## Rules

- Plan-first. CPU on the laptop only: no RAL or GPU runs in this phase.
- Inference (autolens_inference / Insight) for Pandora is a later phase, not this one.
- Merge and issue close stay human.
