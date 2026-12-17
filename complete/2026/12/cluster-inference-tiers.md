Shipped: cluster usability item 5, first cut. The cluster inference family fits the 11-parameter profiling cell with `CertifiedPointSolver` and `al.AnalysisPoint.list_from`, and Pandora is added from the profiling fixture. Closed by the human's /prm on 2026-12-17.

## Merged
- autolens_inference#85 (8efe18ae, 2026-12-17): `_cluster.py` rewritten to the profiling cell, sha256-pinned Simple and Pandora fixtures, Pandora leaves in both planes, and the new rows.

## Results (laptop, JAX CPU FP64, Nautilus)
- Simple converges in both planes and recovers the truth (source ~2 min, image ~5 min per seed).
- Pandora source plane does not converge: seeds disagree and parameters sit on the x5 prior-box edges. Each row carries a `convergence_note`.
- Pandora image plane timed out after 90 min (9,050 calls); 19% of calls flagged and the fallback rescued 63% of those.

## Not shipped (re-filed)
- MACS J0416 port and source-plane sizing, and the Pandora model decision: `draft/feature/autolens/cluster_usability_p5b_macs_and_pandora_inference.md`.

## At merge
- Same lint failure as autolens_inference#80 (`walltime validation is stale`); fixed the same way after merging main (72d30e8). Local gate: 583 passed, 1 skipped.

## Original prompt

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
