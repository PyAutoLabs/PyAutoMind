---
type: feature
target: autolens
epic: cluster-usability
---

Issued: 2026-12-22

# Cluster usability: a cheaper certified solve during fits

3.8 removed the compile and memory blow-up but not the certified solver's time per likelihood call (Pandora about 0.3–0.4 s; MACS about 0.7 s per family, 58.8 s per call at 88 families). That sets image-plane inference time.

The human's choice (2026-12-12): keep development simple. Only pursue fewer refinement levels or slots while sampling, with the full settings for the final model. Not now: warm starts from the previous model's images, or a hybrid local search with a coarse image count. A Lenstool-style local search is not adopted: it misses the unobserved images, which carry about 75% of the χ² away from a good model (scratch `cluster_usability_timing/p38/lenstool/RESULTS.md`).

- Measure time per call and agreement with the full certified χ² on Pandora and a MACS subset, at a few cheaper settings.
- Time the certified solver on GPU first (RAL A100 or the laptop GPU): it may already be fast enough that the CPU settings need little cutting.
