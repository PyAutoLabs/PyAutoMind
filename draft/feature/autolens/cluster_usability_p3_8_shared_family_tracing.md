---
type: feature
target: autolens
epic: cluster-usability
phase: 3.8
---

# Cluster usability 3.8: trace all point families through the lens model once

## Why (evidence: autolens_profiling#555, phase 3.7)

MACS J0416 (88 families, 237 images, 222 dPIE mass profiles, 57 source redshifts) cannot be compiled as a full likelihood. A cluster fit sums one `AnalysisPoint` per family, as a `FactorGraphModel` does and as the profiling driver does (`autolens_profiling/scripts/misc/likelihood_breakdown/cluster_standard.py:476-482`). Each family ray-traces the whole tracer at its own few positions, so under JIT every family carries its own copy of all 222 profiles' deflections and their `jacfwd` Jacobian. Nothing is shared.

Measured on the laptop CPU (JAX FP64, solved source-plane arm, scratch `cluster_usability_timing/macs/`):

| Families | Lower | Compile | Peak memory | Warm call |
|---|---|---|---|---|
| 1 | 30 s | 130 s | 5.4 GB | 3.1 ms |
| 2 | 70 s | 280 s | 13.4 GB | 4.8 ms |
| 8 | — | killed at 1010 s | 30.6 GB | — |

Each family adds about 24 MB of HLO, 35 s of lowering, 140 s of compile and 6–8 GB of peak memory. At 88 families that is about 700 GB and over 4 h of compile. Pandora (7 families) compiled only because it is small; its cold compile of about 6 minutes has the same cause.

## Goal

A cluster likelihood whose compiled size grows with the number of mass profiles, not with families × profiles. Evaluate each lens plane's deflections (and the Jacobian, where the fit needs it) once on the concatenated positions of every family, then split the results per family. For a single lens plane, tracing to each source redshift is then only a distance-ratio scaling.

## Questions for planning

- Where should the batching live: a multi-dataset point analysis in PyAutoLens (one analysis over a list of `PointDataset`s), a shared-tracing cache inside the factor graph, or a vmap over families in the fit classes? Which keeps `FactorGraphModel` cluster scripts working unchanged?
- Multi-plane lenses (more than one lens redshift): does the shared evaluation still hold, or does it apply per plane?
- Image-plane fits: the certified solver runs per family. Can its tracing share the same batched deflections, or does 3.8 cover the source plane only first?
- `jacfwd` of 222 profiles: can the Jacobian be built analytically or once per plane instead?
- MACS's 214 circular dPIEs run through the elliptical code path. Is a circular fast path worth it?

## Acceptance

- Source-plane and image-plane log likelihoods identical (or within fp64 round-off, stated) to the per-family sum, on Simple, Pandora and a MACS subset.
- MACS J0416 compiles all 88 families on the laptop CPU within its memory, or on one RAL `ral` CPU node, and its full profiling rows land in autolens_profiling under phase 3.7's fixture.
- Pandora's compile time and memory re-measured before and after.

## Also open from 3.7

At the published MACS model, image-plane family `point_1` returns NaN in both eager and JIT, even with the fallback solver settings: the certified solve is flagged and finds 6 images for 3 observed. Check how many other families do the same before the full rows.
