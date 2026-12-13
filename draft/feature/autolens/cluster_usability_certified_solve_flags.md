---
type: feature
target: autolens
epic: cluster-usability
---

Filed: 2026-12-13
Consequence: judge

# Cluster usability: flagged certified solves at MACS scale (measure, then make robust)

## Why

The `CertifiedPointSolver` flags a solve when a final cell stays unresolved, and the image-plane likelihood then returns NaN. Host-side searches (Nautilus, emcee, dynesty) re-score a flagged sample once through `AnalysisPoint.fallback_analysis` (twice the slots, a quarter of the stop scale) and resample what is still flagged; device-loop searches resample directly. At MACS J0416's published model, 11 of 88 families are flagged at the default settings (12.3, 12.6, 14.1, 14.2, 16.1, 16.2, 19.1, 19.2, 19.3, 23, 110; every cause "N unresolved final cell(s)", every family predicting more images than observed) and 3 stay flagged after `fallback()` (16.1, 16.2, 23). Evidence: `autolens_profiling/results/cluster/image_plane/macs_j0416/.../experiments/family_scaling/solve_status.json` (3.7, autolens_profiling#556).

The likely consequences at cluster scale have not been measured:

1. **Posterior truncation.** Resampling treats a flagged model as impossible. Failures concentrate where a source sits near a caustic, so a whole region is cut out, not random points: the published best model itself would be rejected.
2. **Fallback cost.** A factor graph cannot say which family flagged, so one flag re-scores all 88 families on the fallback solver, which may undo much of the 3.8 shared-tracing gain.
3. **Memory.** The fallback is a second compiled copy of the whole graph's likelihood (the image plane alone peaked at 17.6 GB in 3.8).

## Phase A: measure (do first)

A short MACS J0416 image-plane sampling pilot (Nautilus, shared tracing via `AnalysisPoint.list_from`) that logs, per batch: the flag rate, the fallback rescue rate, the resample rate, which families flag, and the time spent in the fallback. Also record the same at the published model and at a few prior draws. Use the 3.10 driver and fixture. Pilot locally under a memory guard; propose a RAL run if it is longer than a laptop session.

## Phase B: make the solver robust (shape decided from phase A)

Candidate directions (design ideas, untested):

- **Escalate only the unresolved cells** (local refinement past the fallback's stop scale) instead of re-solving the whole field.
- **Certify merging pairs**: when two images are closer than the stop scale the source is almost on the caustic and the pair is observationally one image; record it as a merging pair rather than failing.
- **Per-family fallback**: the shared trace (3.8) knows each family's solve, so re-score only the flagged family, not the whole graph.
- Relation to `cluster_usability_certified_solve_speed.md` (cheaper solve during fits, GPU first): that draft is about speed; this one about flags. Plan them together if phase A shows the fallback dominates the cost.

Settle with the human which direction(s) to take once phase A's numbers are in.
