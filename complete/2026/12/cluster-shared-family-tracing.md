# Trace every point family through the lens model once (cluster usability 3.8)

- Issue: https://github.com/PyAutoLabs/PyAutoLens/issues/921
- PRs:
  - https://github.com/PyAutoLabs/PyAutoLens/pull/922 (merged 2026-12-12, `aeb10ddbb`)
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/922
- Epic: cluster-usability, phase 3.8.

## Why
A cluster fit sums one `AnalysisPoint` per family in a `FactorGraphModel` compiled as one function, so each family carried its own trace of the whole lens model and its `jacfwd` Jacobian. MACS J0416 (88 families, 222 dPIEs) could not compile: about 140 s and 6–8 GB per family (3.7, autolens_profiling#556).

## What shipped
- `al.AnalysisPoint.list_from(dataset_list, solver, fit_positions_cls=..., **kwargs)`: one analysis per family sharing a `PointFamilyContext` (`autolens/point/model/family.py`).
- The lead factor's `shared_state_from` (existing PyAutoFit hook; no PyAutoFit change) evaluates the lens plane's deflections and Hessian once at every family's positions and rescales per family; image-plane fits with the certified solver solve every family in one batched `_solve_batch` call. Each factor seeds its slice into its fit's memo.
- Per-family fallback, logged once per reason: NumPy, more than one mass plane, mass fields, differing models, tracer-structure mismatch, eager image-plane solves. Old construction unchanged.

## Results
- Identity: MACS first 8 families bit-identical; Pandora 1.1e-15 / 3.1e-15; Simple 3.8e-16 / 6.3e-15; forward gradients 2.7e-15 / 2.3e-11.
- Pandora 7 families, per family → shared: source 205 → 23 s compile, 7.2 → 1.0 GB; image 262 → 38 s, 8.7 → 1.5 GB.
- MACS 88 families, shared: source 28.6 MB HLO, 218 s, 6.3 GB, 19.6 ms; image 51.4 MB, 190 s, 17.6 GB, 58.8 s per call. Image sum NaN (11 flagged families); sum over the 77 solving −89316.881.
- Tests: PyAutoLens 1341 passed; PyAutoFit 4529; smoke 4/4. CI first failed in `unittest-nojax` because the new JAX subprocess test didn't skip without jax; fixed with `pytest.importorskip("jax")`.

## Lenstool comparison (research, not adopted)
A JAX port of Lenstool's local image search (scratch `cluster_usability_timing/p38/lenstool/RESULTS.md`) is 18–109 ms per call on Pandora against the certified solver's ~0.3–0.7 s, but it never searches for unobserved images, which carry ~75% of the χ² away from a good model, and its not-found rule either zeroes or rejects. The human chose to keep the certified solver and pursue only a cheaper certified solve during fits (GPU first).

## Follow-ups
Drafts: `cluster_usability_p3_9_workspace_list_from.md`, `cluster_usability_p3_10_macs_full_rows.md`, `cluster_usability_certified_solve_speed.md`. Image-plane memory grows with family count (17.6 GB at 88); `lax.map` chunking is the lever if a GPU or batched search needs it.

## Original prompt

---
type: feature
target: autolens
epic: cluster-usability
phase: 3.8
issue: https://github.com/PyAutoLabs/PyAutoLens/issues/921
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
- Image-plane fits: the certified solver runs per family. Can its tracing share the same batched deflections, or does 3.8 cover the source plane only first? See "Image-plane routes" below.
- `jacfwd` of 222 profiles: can the Jacobian be built analytically or once per plane instead?
- MACS's 214 circular dPIEs run through the elliptical code path. Is a circular fast path worth it?

## Image-plane routes (research both; the certified route is preferred)

The human's preference is a fast certified solver. It may not be feasible at MACS scale, so 3.8 measures both routes before choosing.

1. **Certified solver, batched (preferred).** Every family starts from the same image-plane grid over the same field box; with one lens redshift its deflections differ between families only by a distance-ratio rescaling, so compute them once and share them. Then `vmap` one copy of the solver over families instead of unrolling 88. Each family still refines its own triangles. Open: the solver's data-dependent loops and slot rule (R7B) under `vmap` (lanes run until the slowest finishes; array sizes must be fixed and shared), and whether fixed iteration counts are needed. Fallback: compile one family's solve once and call it per family (slower per call, but compiles).
2. **Local image finding, Lenstool-style (alternative).** As we understand Lenstool's image-plane χ², it does not search the whole field: it finds each predicted image locally, near its observed image, by inverting the lens mapping in a small neighbourhood, and penalises families whose predicted image count does not match. A fixed-step local search per observed image has fixed shapes, so all 237 images batch in one `vmap`. Trade-off: it cannot find predicted images nobody observed, which is what the certified solver catches; the certified solver would then check the final model rather than run in every likelihood call. First step: confirm how Lenstool actually does this from its source or documentation (Jullo et al. 2007, and Lenstool's chi-squared source code), not from memory.

Compare the two on Simple, Pandora and a MACS subset: compiled size and memory against family count, warm time per call, agreement of log likelihoods, and which images each finds or misses.

## Follow-on target: image-plane speed per call (after the compile/memory work)

3.8's batching fixes compile time and memory, but not the certified solver's time per likelihood call (Pandora about 0.38 s clean; 0.71 s measured with the CPU shared). That cost sets how long image-plane inference takes: 10,000–50,000 evaluations is roughly 1–5 h of likelihood time. The Lenstool-style local search is 18–109 ms per call but misses the unobserved images, which carry about 75% of the χ² away from a good model, so it is not adopted (scratch `p38/lenstool/RESULTS.md`).

The human's choice (2026-12-12): keep development simple. Pursue only **a cheaper certified solve during the fit**: fewer refinement levels or slots while sampling, the full settings for the final model. Measure time per call and agreement with the full certified χ² on Pandora and a MACS subset. Not now: warm-starting from the previous model's images, or a hybrid local search plus coarse image count. GPU may make the certified solver much faster per call, so measure it on GPU too before deciding how far to cut the CPU settings.

## Acceptance

- Source-plane and image-plane log likelihoods identical (or within fp64 round-off, stated) to the per-family sum, on Simple, Pandora and a MACS subset.
- MACS J0416 compiles all 88 families on the laptop CPU within its memory, or on one RAL `ral` CPU node, and its full profiling rows land in autolens_profiling under phase 3.7's fixture.
- Pandora's compile time and memory re-measured before and after.

## Also open from 3.7

At the published MACS model, the eager per-family image-plane solve (all 88 families, full model, autolens_profiling#556) completes for 77 families. 11 are flagged and return NaN: 12.3, 12.6, 14.1, 14.2, 16.1, 16.2, 19.1, 19.2, 19.3, 23 and 110; 16.1, 16.2 and 23 stay flagged after `fallback()`. A JIT image-plane likelihood over all 88 would therefore be NaN at the published model, whichever route 3.8 takes. Many complete families also predict 3 images where 2 are observed (log L −6905 for 210.4), not yet investigated. (An earlier "point_1 NaN" came from a family-subset normalisation bug, fixed in #556.)
