# MACS J0416 fixture and family-scaling evidence (cluster usability 3.7)

- Issue: https://github.com/PyAutoLabs/autolens_profiling/issues/555
- PRs:
  - https://github.com/PyAutoLabs/autolens_profiling/pull/556 (merged 2026-12-12, `111d76cc2`)
- Epic: cluster-usability, phase 3.7. Full rows wait on phase 3.8 (`draft/feature/autolens/cluster_usability_p3_8_shared_family_tracing.md`).

## What shipped
- `macs_j0416_cluster/`: downloads `best.par`, `obs_arcs.cat` and `chires.dat` into a gitignored cache, checked against the gallery's sha256 pins (no licence stated, so nothing is committed). The tracer builder is ported from the gallery; the `af.Model` frees the four largest dispersions on 1% Gaussians. Family subsets keep an empty galaxy at the normalisation redshift z = 6.629, so they trace exactly as the full model.
- Fixture tests reproduce the gallery witness: family 210.4 χ² = 11.70, image 210.4c = 9.49.
- `cluster_standard.py` runs `macs_j0416` (136×136 solver box at 1″, H0 = 70 cosmology, 20 timed image-plane calls).
- Family-scaling experiment results under `results/cluster/{source,image}_plane/macs_j0416/.../experiments/family_scaling/`.

## Results (laptop CPU, JAX FP64, solved arm)
| Run | Lower | Compile | Peak | Warm median |
|---|---|---|---|---|
| source plane, 1 family | 35.0 s | 131.9 s | 5.4 GB | 2.90 ms |
| source plane, 2 families | 74.9 s | 365.0 s | 13.7 GB | 5.65 ms |
| image plane (fallback), 1 family | 51.3 s | 146.4 s | 6.3 GB | 803 ms |

8 families (source plane) was killed at 30.6 GB after 1010 s. Each family re-traces all 222 dPIEs and their `jacfwd`: about 140 s of compile and 6–8 GB per family, roughly 700 GB and 3–6 h at 88. Image plane at the published model (eager, all 88): 77 solve; 11 flagged and NaN (12.3, 12.6, 14.1, 14.2, 16.1, 16.2, 19.1, 19.2, 19.3, 23, 110), three of them still after `fallback()`. Many complete families predict 3 images for 2 observed (log L −6905 for 210.4), not investigated.

## Shipping note
CI lint failed twice on derived files the local run had not regenerated: `build_dashboard.py` (dashboard and all catalogue shards, the repo's convention on result PRs) and `coverage_matrix.py`. Run every `lint.yml` step, not a subset, before pushing result PRs here.
