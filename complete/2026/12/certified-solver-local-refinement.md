## certified-solver-local-refinement
- issue: https://github.com/PyAutoLabs/PyAutoLens/issues/961
- completed: 2026-12-22
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/966
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/966
- summary: `CertifiedPointSolver` refines the cells it cannot prove before it raises the flag (`refine_levels=16`, on by default; 0 gives the previous solve). A flag clears only when every unresolved cell of the source is settled by the solver's own proofs; overflow and exhausted levels keep it, per source.
- evidence: MACS J0416 published model 11 of 88 flagged families -> 0, finite log likelihood; every flagged default MACS solve of the RAL sweep (1,307), 549 Pandora and 722 Simple replayed with no mismatch. Study: `Science/development/cluster_solver_flags/results/SUMMARY.md`, port checks in its `results/port/`.
- cost: rough (loaded laptop, paired runs): Pandora 7-family likelihood +4 % per call, MACS 8-family solve +10 % with 4 flagged, one flagged MACS family +40 %. MACS 8-family likelihood not timed.
- not covered: nine families the study could not certify (most beside |mu| > 2000 images) stay flagged; search-overflow solves still need the fallback; merging-pair certification and per-family fallback were not pursued.
- next: `draft/feature/autolens/cluster_usability_certified_solve_speed.md` (run times), and re-measuring the MACS J0416 image-plane profiling row (NaN before this change).
- trap: jitted and NumPy MACS log likelihoods differ by 4e-5 in -122,501, spread over all families including unrefined ones; not from this change, cause not confirmed.

## Original prompt

---
type: feature
target: autolens
epic: cluster-usability
---

Filed: 2026-12-13
Issued: 2026-12-22
Consequence: judge

# Cluster usability: flagged certified solves at MACS scale (measure, then make robust)

## Why

The `CertifiedPointSolver` flags a solve when a final cell stays unresolved, and the image-plane likelihood then returns NaN. Host-side searches (Nautilus, emcee, dynesty) re-score a flagged sample once through `AnalysisPoint.fallback_analysis` (twice the slots, a quarter of the stop scale) and resample what is still flagged; device-loop searches resample directly. At MACS J0416's published model, 11 of 88 families are flagged **even with the fallback settings as the primary solver** (stop scale 0.0025″, slot rule R7B): 12.3, 12.6, 14.1, 14.2, 16.1, 16.2, 19.1, 19.2, 19.3, 23, 110; every cause "N unresolved final cell(s)", every family predicting more images than observed. Only a second, finer fallback (stop scale ÷ 16 of the default) certifies 8 of them, leaving 16.1, 16.2 and 23. A real fit never reaches that second step: `AnalysisPoint.fallback_analysis` returns `None` once the solver is already a fallback (R7B), and the default solver's fallback is these settings. So at the published model all 11 families would be NaN in a fit. Evidence: 3.7 `experiments/family_scaling/solve_status.json` and the 3.10 row `results/cluster/image_plane/macs_j0416/jax_cpu_na_fp64/local_laptop/certified_fallback/runtime.json` (`configuration.certified_solve_status`; autolens_profiling#558). (Corrected 2026-12-13: an earlier reading said the fit's fallback rescues 8.)

The likely consequences at cluster scale have not been measured:

1. **Posterior truncation.** Resampling treats a flagged model as impossible. Failures concentrate where a source sits near a caustic, so a whole region is cut out, not random points: the published best model itself would be rejected.
2. **Fallback cost.** A factor graph cannot say which family flagged, so one flag re-scores all 88 families on the fallback solver, which may undo much of the 3.8 shared-tracing gain.
3. **Memory.** The fallback is a second compiled copy of the whole graph's likelihood. The 3.10 MACS image-plane row (fallback settings, vmap batch 3) peaked at 39.3 GB in-process on the 39 GB laptop; one call takes ~65 s on the laptop CPU.

## Phase A: measure (do first)

A short MACS J0416 image-plane sampling pilot (Nautilus, shared tracing via `AnalysisPoint.list_from`) that logs, per batch: the flag rate, the fallback rescue rate, the resample rate, which families flag, and the time spent in the fallback. Also record the same at the published model and at a few prior draws. Use the 3.10 driver and fixture. Pilot locally under a memory guard; propose a RAL run if it is longer than a laptop session.

## Phase B: make the solver robust (shape decided from phase A)

Candidate directions (design ideas, untested):

- **Escalate only the unresolved cells** (local refinement past the fallback's stop scale) instead of re-solving the whole field.
- **Certify merging pairs**: when two images are closer than the stop scale the source is almost on the caustic and the pair is observationally one image; record it as a merging pair rather than failing.
- **Per-family fallback**: the shared trace (3.8) knows each family's solve, so re-score only the flagged family, not the whole graph.
- Relation to `cluster_usability_certified_solve_speed.md` (cheaper solve during fits, GPU first): that draft is about speed; this one about flags. Plan them together if phase A shows the fallback dominates the cost.

Settle with the human which direction(s) to take once phase A's numbers are in.

## Decision (human, 2026-12-22)

Phase A was replaced by a standalone study (`Science/development/cluster_solver_flags`, `results/SUMMARY.md`): refining only the unresolved cells certified 4,047 of 4,065 flagged solves with no silent loss. The human approved the port plan in chat ("Approve the plan"); it is on the issue. Merging-pair certification and per-family fallback are not pursued here.
