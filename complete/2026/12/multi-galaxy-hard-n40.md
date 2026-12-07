Shipped: a multi_galaxy_hard N=40 lensing cell (3 PowerLaw+MGE lenses, shear, 2 MGE sources at one redshift), carried from simulation through profiling to a sampler comparison, and on to Pulse and Insight. Closed by the human's /prm on 2026-12-07.

## Merged
- PyAutoPulse#99 (443e33a2, 2026-12-03): the `multi_galaxy_hard` dataset type in profiling-summary@3.
- autolens_profiling#541 (b9bb627f, 2026-12-03): the N=40 MGE cell with RAL CPU and A100 rows, ingested into Pulse.
- autolens_inference#78 (854e6f28, 2026-12-07): 12 sampler rows (Nautilus A100/CPU, the af.NSS baseline and the A–I settings scan) and the GalileanNS summary in `results/misc/galilean_ns_mgh40/`, with provenance pointing at Science/development/galilean_ns, where the kernel stays uncommitted. Insight ingests these on its dashboard refresh.

## Findings (N=40, realistic priors)
- **Nautilus does not scale to high N** (human ruling 2026-12-07). n_live 150 on the A100 completed in a wrong mode (max log L −479,010 against +26,338 at truth). n_live 500 timed out after 16 h on the A100 and after 4 days on the numba CPU.
- **af.NSS needs decorrelation at d=40.** H (250/125/40) gave log Z 26,136.0 ± 1.2 and I (500/100/20) gave 26,138.3 ± 0.7; both found the true mode. The 5-step runs scattered by 58 nat (26,098–26,156), and every run with n_live ≤ 250 at 5 steps ended in a wrong mode.
- **GalileanNS recovered the truth** with log Z 26,145.2 ± 0.7 in 11.6 h, about 8 nat above the H/I reference.
- The `timing_comparable` exporter change was not needed: leg I finished without resuming.

## Follow-on
- autolens_profiling#544 (multi-galaxy-hard-pixelized): its inference phase is now unblocked.

## Original prompt

# Add a multi_galaxy "hard" MGE cell at N=40 (3 lenses + 2 sources) for the Galilean vs Nautilus comparison

Type: feature
Target: autolens_profiling
Repos:
- @autolens_profiling
- @PyAutoPulse
- @autolens_inference
- @PyAutoInsight
Themes:
- profiling
- samplers
Difficulty: medium
Priority: medium
Status: draft
Consequence: judge
Lane: any
Filed: 2026-12-02
Issued: 2026-12-02
Issue: https://github.com/PyAutoLabs/autolens_profiling/issues/540

## Request (verbatim)

> We just did a comparison of Galilean NS to Nautilus and Nautilus won by a lot. But this was for our bog
> standard N=15 HST MGE example. I want a lensing use case which goes to N=40, can you check if
> autolens_profiling has one? I think extended multi_galaxy to have a "hard" dataset with 3 lenses and
> maybe 2 sources (MGEs) is a good way to achieve that.
>
> (follow-up) one redshift, cost per call going up is fine, yes in autolens_profiling.

## Context found

- No lensing cell in autolens_profiling reaches N≈40: `multi_galaxy/mge` (HST) has `prior_count` 20,
  `group/mge` (Euclid) 21, both built by `scripts/misc/cell_builders/galaxy_group.py::build_model`.
- `scripts/misc/simulators/group4_mge.py` (4 lenses + 4 sources, autolens_profiling#82) is an orphan:
  its search harness survives only as `scripts/misc/searches/__pycache__`, and its dataset is not on disk.

## Agreed design

- A new dataset type next to `multi_galaxy` in `SPECS` of `galaxy_group.py` (HST), reusing the
  standard-cell likelihood / runtime / parity machinery (`galaxy_group_standard.py`).
- 3 lenses, each: MGE light (20 Gaussians; centre + ell free = 4) + PowerLaw mass with centre free under
  tight Gaussian priors (centre 2 + ell 2 + einstein_radius 1 + slope 1 = 6) → 30.
- ExternalShear → 2.
- 2 MGE sources, both at z=1.0 (one source plane; no double source plane) → 4 each = 8.
- Total N=40 — verify with `model.prior_count`.
- Higher per-call cost (100 linear Gaussians vs 60) is accepted.
- Deliverables here: simulated dataset, cell scripts (mge variant: runtime, breakdown, gradient breakdown),
  a local `--fast` runtime row. The Galilean vs Nautilus sampler comparison runs in autolens_inference
  (see the scope extension below).

## Scope extension (human, 2026-12-02): flow all the way to PyAutoPulse and PyAutoInsight

> looks good have this flow all the way up to PyAutoPulse and PyAutoInsight

Decisions (human, 2026-12-02):
- Name: new dataset type `multi_galaxy_hard` (keys `multi_galaxy_hard/mge/hst`); additive entry in Pulse's
  profiling-summary@3 `DATASET_TYPES` and the autolens_profiling / autolens_inference catalogues.
- Galilean NS: the kernel stays in `Science/development/galilean_ns` (uncommitted until the colleague
  agrees). Run it there on the committed N=40 dataset/model and commit only its result/summary JSON to
  autolens_inference, provenance naming the local folder. Nautilus and af.NSS run from autolens_inference.
- RAL: go given for the CPU + A100 profiling legs and the A100 sampler runs, per policy/hpc_ral.md, once each
  local pilot passes.

Previous comparison (N=15 HST MGE, A100, `Science/development/galilean_ns/STATUS.md`): Nautilus n_live 500
10.6 min / 104.6k calls; af.NSS 32.8 min / 669k; GalileanNS 77.4 min / ~3.7M gradient calls. All recover truth.

## Decision (human, 2026-12-02): add a CPU Nautilus leg to phase 3

Phase 3 runs on the A100 like the N=15 comparison (Nautilus n_live 150 + 500, af.NSS n_live 500; GalileanNS
in phase 4), plus one extra leg: **Nautilus n_live 500 on a `ral` CPU node** (`--partition=ral` only, 8 cores,
one process per core, NUMBA/JAX threads pinned to 1 per worker), recorded in autolens_inference next to the A100
runs, so Insight shows the GPU-free production route. Compare it against the A100 runs as node throughput.
Gradient samplers (af.NSS, GalileanNS) stay A100-only.

## Decision (human, 2026-12-02): realistic priors for the phase 3/4 sampler runs

The sampler model in autolens_inference uses realistic priors, not the profiling cell's narrow truth priors:
library defaults for every parameter (as the N=15 `searches_minimal/_setup.py` model), except each lens's light
and mass centre, which get a GaussianPrior sigma 0.1" on the observed galaxy position (prevents label switching
between the three lenses). Still N=40, same dataset. The profiling cell keeps its narrow priors (they only set
the timed likelihood point). Phase 3 runs on the A100 are standard Nautilus (n_live 150 + 500) and af.NSS 500;
no ring/GPU-feed Nautilus (human, 2026-12-02).
