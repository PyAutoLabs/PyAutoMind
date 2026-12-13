---
type: feature
target: autolens_profiling
epic: cluster-usability
phase: 3.10
---

Issued: 2026-12-13

# Cluster usability 3.10: MACS J0416 full 88-family profiling rows

After PyAutoLens#922 (3.8) merges, give MACS J0416 its headline rows in `autolens_profiling` using the 3.7 fixture (`macs_j0416_cluster/`) and `--instrument macs_j0416`, with the driver building its analyses through `al.AnalysisPoint.list_from`.

- Source plane and image plane (certified fallback settings), laptop CPU JAX FP64. 3.8 measured 88 families at 28.6 MB / 218 s / 6.3 GB / 19.6 ms (source) and 51.4 MB / 190 s / 17.6 GB / 58.8 s per call (image).
- The image-plane full sum is NaN at the published model (11 families flagged: 12.3, 12.6, 14.1, 14.2, 16.1, 16.2, 19.1, 19.2, 19.3, 23, 110). Record the full row as NaN-with-reason plus the sum over the 77 families that solve, and decide with the human whether the headline row uses the 77.
- Re-time Pandora's rows with `list_from` as well, so the board shows the shared-tracing numbers.
- Run every `lint.yml` step locally (dashboard and coverage regeneration included) before pushing.
