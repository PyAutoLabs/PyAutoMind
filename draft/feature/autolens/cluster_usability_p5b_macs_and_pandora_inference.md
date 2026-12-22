---
type: feature
target: autolens_inference
epic: cluster-usability
phase: 5b
---

Filed: 2026-12-17
Consequence: judge

# Cluster usability 5b: MACS J0416 source-plane inference, and a Pandora model that converges

- Status: split out of `cluster-inference-tiers` at close-out. Item 5's first cut shipped in `complete/2026/12/cluster-inference-tiers.md` (autolens_inference#85); this is what remains of it.

1. **MACS J0416, source plane only.** The inference family still refuses MACS. Port it from the profiling fixture, size it on the laptop (24.6 ms per call, 264 s compile, 3.10), then propose a RAL run. Its fitted best model becomes the starting point for image-plane checks; the flagged-solve work it was meant to feed shipped 2026-12-22 from the published model instead (`complete/2026/12/certified-solver-local-refinement.md`). MACS image-plane inference waits for that work (human ruling 2026-12-13).
2. **Pandora.** The 11-parameter cell (fixed host mass, fixed member scalings) did not converge in the source plane: seeds disagree and `main_0` loses its mass to the members. Decide the model first (free host mass?), with the human, then re-run. The image plane is not laptop-sized (9,050 calls in 90 min).
3. Pandora post-fit visuals take ~30 min per run against 4-8 min of sampling; measure whether that belongs here or in item 4.

Record each run's Insight `inference-summary` row. Ledger: `draft/feature/autolens/cluster_usability.md` (2026-12-13 entry).
