# MACS J0416 full 88-family profiling rows via shared family tracing (cluster usability 3.10)

- Issue: https://github.com/PyAutoLabs/autolens_profiling/issues/558
- PRs:
  - https://github.com/PyAutoLabs/autolens_profiling/pull/559 (merged 2026-12-13, `99618e530`)
- Epic: cluster-usability, phase 3.10.

## What shipped
- `scripts/misc/likelihood_breakdown/cluster_standard.py` builds the timed JAX likelihood with `al.AnalysisPoint.list_from` (PyAutoLens#922) and sums it through the lead factor's `shared_state_from`, as `FactorGraphModel` does. The eager NumPy reference stays per family. Rows record `family_tracing` (mode, `shared_state_used`) and, beside the full per-family sum, `non_finite_families`, `finite_sum` and `n_finite_families`.
- New MACS J0416 rows: source plane, and image plane on the certified fallback settings (`certified_fallback/`). Pandora (source, image default, image fallback) and Simple (source, image) rows re-timed with the shared driver. Derived files regenerated.
- The PyAutoArray#738 census-range fix (also in autolens_profiling#557).

## Results (laptop i9-10885H CPU, JAX FP64, steady median per call)
| Row | Before | Now | Compile |
|---|---:|---:|---:|
| MACS source plane (88 families) | — | 24.6 ms | 264 s |
| MACS image plane, fallback settings | — | 65.2 s (vmap 3: 67.6 s/call) | 374 s |
| Pandora source plane | 9.76 ms | 2.07 ms | 37 s |
| Pandora image plane, default | 378.9 ms | 366.1 ms (JIT NaN: point_3, point_4) | 44 s |
| Pandora image plane, fallback | 772.9 ms | 835.6 ms | 55 s |
| Simple image plane | 45.66 ms | 35.59 ms | 12 s |
| Simple source plane | 0.52 ms | 0.63 ms | 1 s |

MACS image-plane headline is the full 88-family sum, NaN (human 2026-12-13): even on the fallback settings the certified solve flags 12.3, 12.6, 14.1, 14.2, 16.1, 16.2, 19.1, 19.2, 19.3, 23 and 110 at the published model; the 77 that solve sum to −89316.88. Only a second, finer fallback (which a fit never runs) certifies 8 of the 11. Peak 39.3 GB in-process on the 39 GB laptop. The default-settings MACS image row was not run.

## Follow-ups
- `draft/feature/autolens/cluster_usability_certified_solve_flags.md`: measure flagged solves during a MACS fit, then make the solver robust.
- The laptop RSS guard in the scratch runner watched the `timeout` wrapper, not Python; the in-process `resources.peak_rss_gb` is the reliable figure.

## Original prompt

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
