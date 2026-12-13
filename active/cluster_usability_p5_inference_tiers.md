---
type: feature
target: autolens_inference
epic: cluster-usability
phase: 5
---

Filed: 2026-12-13
Issued: 2026-12-13
Consequence: judge

# Cluster usability 5: cluster inference on the three tiers (source plane first; image plane where it solves)

Item 5 of the [cluster usability ledger](../autolens/cluster_usability.md), inference side: run the cluster searches on each tier through `autolens_inference` and Insight, and record convergence, cost and agreement with the simulated truth (Simple) or the reference model (Pandora gallery start, MACS J0416 Bergamini et al. 2022).

Human ruling (2026-12-13): no image-plane inference where the certified solve is NaN. The source plane never solves the lens equation, so it cannot be flagged; the workspace's own workflow searches in the source plane and validates in the image plane. Order:

1. **Simple, both planes, laptop.** The existing Simple cluster rows (`results/cluster/{source,image}_plane/simple/`) are on release pin 2026.10.25.1 with the old `dPIEMassB0Sph` model and the triangle solver. Realign to the current profiling cell (gallery velocity-dispersion dPIE, `CertifiedPointSolver`, `AnalysisPoint.list_from`) and re-run.
2. **Pandora, source plane and image plane, laptop.** New: the 7 gold families, 188 scaling members, the profiling fixture (`autolens_profiling/pandora_cluster/`). Image plane on the certified default with the fit's fallback; record how often solves flag and are rescued during sampling.
3. **MACS J0416, source plane only.** Size it on the laptop (24.6 ms per call, 264 s compile, 3.10), then propose a RAL run. Its fitted best model becomes the starting point for `draft/feature/autolens/cluster_usability_certified_solve_flags.md` phase A.

MACS image-plane inference waits for the flagged-solve work.

Record each run's Insight `inference-summary` row; report which tiers completed and any run limits.
