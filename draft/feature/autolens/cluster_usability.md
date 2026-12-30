# Cluster usability — from the first plot to a paper-scale fit

Type: feature
Target: PyAutoLens
Epic: cluster-usability
Priority: high
Status: Simple, Pandora and MACS J0416 figures live on PyAutoEyes. Pandora CPU profiling complete (autolens_profiling#550, #552). Phase 4a timings merged 2026-12-11 (autolens_workspace_developer#149, record `complete/2026/12/cluster-tutorial-timing.md`); phase 4b one-Hessian fix merged 2026-12-11 (PyAutoGalaxy#843, PyAutoLens#917, record `complete/2026/12/cluster-critical-curve-speed.md`), pending release. Phase 4c merged 2026-12-11 (PyAutoPulse#106, autolens_profiling#554, record `complete/2026/12/cluster-script-timings.md`; RAL CPU rows current: simulator 43.1 s cold, Pandora cached fit 1005 s, result figures still capped). Phase 4d merged 2026-12-11 (PyAutoGalaxy#846 content-keyed Hessian cache, PyAutoLens#919 NumPy point visualization; record `complete/2026/12/cluster-visualization-hessians.md`, pending release): the laptop cold tutorial now completes in 1784 s (fit 1123 s, `hessian_from` 365 s). Phase 4e merged 2026-12-12 (PyAutoFit#1853, record `complete/2026/12/cluster-likelihood-retrace.md`, pending release): the remaining "eager" Hessians were three full traces of the likelihood; the preflight trace is now reused and the summary timing no longer recompiles, so Pandora traces once instead of three times with results bit-identical (cold laptop 1784 → 1756 s on a slower day; `perform_update` 584 → 389 s). Phase 3.7, MACS J0416 CPU profiling (autolens_profiling#556, merged 2026-12-12, record `complete/2026/12/cluster-macs-profiling.md`): fixture and gallery witness done, but full rows are blocked because the JIT compile unrolls every family (~140 s and 6–8 GB per family, ~700 GB at 88); 11 of 88 families are NaN in the image plane at the published model. Phase 3.8 merged 2026-12-12 (PyAutoLens#922, record `complete/2026/12/cluster-shared-family-tracing.md`, pending release): `al.AnalysisPoint.list_from` traces the lens model once for every family; MACS compiles all 88 families (source 28.6 MB / 218 s / 6.3 GB; image 51.4 MB / 190 s / 17.6 GB), identity to round-off. The Lenstool-style local search was researched and not adopted (it misses the unobserved images, ~75% of the χ²). Phase 3.9 complete 2026-12-14 (complete/2026/12/cluster-list-from.md; autolens_workspace#744, HowToLens#144, autolens_profiling#557; issue autolens_workspace#743): the cluster scripts use `list_from`; Pandora's cold first likelihood batch (JAX compile) fell from 256 s to 44 s on the laptop. Phase 3.10 PR open 2026-12-13 (autolens_profiling#559, issue #558): the cluster driver uses shared family tracing; MACS J0416 source plane 24.6 ms per call (88 families, compile 264 s); MACS image plane on the fallback settings 65.2 s per call with a NaN headline (11 families flagged even on the fallback settings at the published model; the 77 that solve sum to −89316.88; peak 39.3 GB); Pandora source plane 9.76 → 2.07 ms. Flagged-solve robustness DONE 2026-12-22 (`complete/2026/12/certified-solver-local-refinement.md`, PyAutoLens#966: 0 of 88 MACS families flagged at the published model); next, a cheaper certified solve during fits (option 1 only, GPU first).
Consequence: judge

Prioritise this work ahead of the [cluster strong-lensing science epic](source_cluster_arc.md). The goal is to make today's cluster modelling usable at three scales. A reader should be able to see the constraints, identify which multiple-image family fits poorly, and follow that family into a diagnostic figure. The same examples should tell developers how runtime and inference behave as the science case gets harder. New lensing methods belong in the science epic.

## Three datasets shared across projects

| Dataset | Science case | What it should demonstrate |
| --- | --- | --- |
| **Simple** | The simulated introductory cluster with two multiple-image families. Use it throughout the core workspace walkthrough. | A newcomer can load the catalogue, recognise each family in the image and interpret a first fit. It also provides a quick baseline for all three projects. |
| **Intermediate** | Pandora (Abell 2744), with seven observed gold families, 24 catalogued images and 188 scaling members. Use it as the first real-data example. | Family markers and the legend stay readable in a crowded field. Profiling and inference exercise multiple source redshifts and a larger galaxy population. |
| **Complex** | MACS J0416, the PyAutoLens II cluster case. Use the [Bergamini et al. published best model](https://www.fe.infn.it/astro/lensing/M0416_Bergamini22/) with 237 images across 88 families and 222 mass components. | Figures, runtime measurements and inference runs exercise the family catalogue and member population of the paper fit. Pin the model revision and input checksums. Use the case study’s download procedure while redistribution terms are checked. Record the fit configuration for any reduced pilot. |

For each tier, record the input provenance, family IDs and redshifts, member catalogue, model configuration and image scale. Use those identifiers across the workspace, visualization, profiling and inference projects so that a result labelled “intermediate” can be traced to the same Pandora case. Distinguish observed constraints, simulated truth and paper reference models when judging a fit.

## Proposed work in priority order

1. **Establish the datasets and protect profiling inputs.** Inventory the existing examples against the three tiers. Profiling issue [#445](https://github.com/PyAutoLabs/autolens_profiling/issues/445) closed with [PR #532](https://github.com/PyAutoLabs/autolens_profiling/pull/532). Before reusing Simple, the cache guard checks that the member CSV exists and deserializes the tracer. The follow-up in [profiling #537](https://github.com/PyAutoLabs/autolens_profiling/pull/537) validates a present but unusable scaling catalogue with the consuming reader before profiling. A missing or unusable catalogue, or a tracer that fails to deserialize, should stop the run with the offending path and instructions to preserve the directory and regenerate a fresh copy. Exercise stale and current fixtures, checking that rejected fixtures remain intact and a current fixture reaches profiling.

2. **Make the first figure worth opening.** Keep the cluster-level `dataset.png` and add a view of the observed family positions over the cluster image. Use that overlay as the first workspace view when imaging is available. Compare the stretch, colormap, figure size and field framing on all three tiers. On a field spanning −30″ to +30″ the arcs, lens galaxies and family markers should be individually recognisable. Also inspect the larger Pandora cutout shown by the current example. Reproduce the sequence of empty Matplotlib windows in an interactive run and verify that every window the introductory script opens contains an intended figure.

3. **Show which family drives a poor fit.** In the cluster fit overview, including the image-backed and points-only views, keep the family redshift and replace the legend's error-bar value with that family's total χ² from the fitted likelihood. Label source-plane χ² explicitly when that is the quantity fitted. Use one value per family. Check the displayed values against the fit object with a deliberately poor family, then follow it into the per-image diagnostic. Suppress the default per-family dataset and old summary plots. The detailed `point_#/fit_per_image.png` becomes `point_#/fit.png`. Review the saved and interactive figures together through `autolens_visualization` and Eyes.

4. **Measure and improve the slow paths.** Time `scripts/cluster/start_here.py` and `scripts/cluster/simulator.py` separately. For the tutorial, distinguish first download, cached load, first useful figure and fit time. For the simulator, distinguish setup, first JAX compilation, synchronised warm execution and file output. Record dataset, backend and hardware. Optimise the measured bottleneck, then repeat the timings and compare outputs on the same inputs.

5. **Exercise real workloads in Pulse and Insight.** Run the profiling and inference examples on each tier. Through `autolens_profiling` and Pulse, measure the likelihood and solver workloads used by the corresponding fit. Through `autolens_inference` and Insight, run the searches and record convergence, cost and agreement with simulated truth or the paper reference where applicable. Report which tiers completed and any run limits alongside the results.

6. **Review the workspace examples with the author.** Use Brain's workspace documentation agent to compare the cluster scripts with established introductory examples. First review a proposed reading order and a before/after excerpt from `start_here.py` with Jammy. Then review each example in turn. Teach the CSV API through the walkthrough, retain `csv_api.py` as a separate reference away from the core entry points, and propose where the mass-parameterization material belongs once readers have fitted Simple. Settle the sequence and level of detail together before rewriting the package.

## Author review of the Simple figures

The author approved the Simple → Pandora → MACS J0416 progression and reviewed the two-family Simple simulation. Keep the greyscale image stretch and distinguish the two families by both colour and shape (amber circles and cyan diamonds in Simple). Check the palette and legend on Pandora and MACS J0416 as their catalogues are added.

The default family fit figure has four panels:

| | Left | Right |
| --- | --- | --- |
| Top | Cluster overview with family redshifts, the fitted statistic, and image numbers for the selected family. | One equally scaled zoom per image. For an image-plane fit, draw the observation, paired model position and positional uncertainty. For a source-plane fit, draw the back-traced observation, its propagated uncertainty and the fitted source centre. |
| Bottom | Per-image contributions ranked from largest to smallest. | All images of the selected family back-traced to their source plane, with the fitted source centre marked. Keep this context for either likelihood. |

Use PyAutoLens spatial-axis conventions in arcseconds. Centre each individual zoom on its actual observed or back-traced coordinates. Keep the two lower plotting areas the same size. Offer a single shared-coordinate detail panel as an option.

Up to six image zooms fit on one page in image-number order. For larger families, put the six largest contributions on page one and continue in groups of six. Preserve original image numbers, repeat the overview, full ranking and source-plane summary, and highlight the images on each page. The scratch renderer exercised six- and seven-image synthetic layouts in both planes.

Use the statistic supplied by the fitted likelihood. In particular, a nearest-image displacement alone cannot represent an all-pairs mixture. If a repeat-pairing fit penalizes an unmatched prediction, identify that penalty separately so the reader can reconcile the plotted contributions with the family total.

The Simple family diagnostics, cluster dataset and walkthrough figures, and standalone point-source styling merged in [PyAutoLens #884](https://github.com/PyAutoLabs/PyAutoLens/pull/884). The production gallery merged in [autolens_visualization #20](https://github.com/PyAutoLabs/autolens_visualization/pull/20). With a 0.003″ offset in the first source’s y coordinate, image 4 contributes 66.44 of the family’s 88.22 source-plane χ² and 66.11 of its 86.80 image-plane χ². The saved figures and the interactive figure construction were checked on Simple.

[PyAutoEyes #36](https://github.com/PyAutoLabs/PyAutoEyes/pull/36) published the updated [live Eyes dashboard](https://pyautolabs.github.io/PyAutoEyes/). At publication it offered 311 distinct figures, including 86 PyAutoLens figures. All 30 cluster and standalone point-source PNGs matched their gallery manifest checksums.

## Pandora publication

The [workspace catalogue](https://github.com/PyAutoLabs/autolens_workspace/blob/ba7f7738538069ea4c725a3797b10582eb970d0e/dataset/cluster/a2744/point_datasets.csv) has 24 observed positions across seven families. In catalogue order the image counts are 3, 4, 4, 3, 3, 3 and 4. The dataset README and walkthrough now use the measured count.

The first review uses the cached 600 × 600 HST H-band cutout at 0.3″ per pixel. The catalogue axes increase east and north. The cutout’s FITS columns increase west and its rows increase north. The review reoriented the raster and used its reference pixel to place the catalogue origin. Across all 24 positions the largest difference between the catalogue’s tangent-plane approximation and the FITS WCS was 0.0036″. The workspace and gallery now share this registration.

The source-plane diagnostic uses the two CSV dPIE galaxies, the CSV NFW halo and all 188 scaling members. The lens parameters are fixed at a starting configuration, with member reference velocity dispersion 150 km/s and an analytically solved centre for each source. At this starting point, `point_6` contributes 14,234.79 to the position χ², including 6,397.30 from image 4. The author approved this diagnostic and the registered overlay.

[Workspace #686](https://github.com/PyAutoLabs/autolens_workspace/pull/686) merged the HST registration, the corrected image count and the pinned cutout download. [Gallery #21](https://github.com/PyAutoLabs/autolens_visualization/pull/21) merged four cluster overviews and seven source-plane family figures. [PyAutoEyes #37](https://github.com/PyAutoLabs/PyAutoEyes/pull/37) published all eleven under `PyAutoLens → cluster_pandora` on the [live Eyes dashboard](https://pyautolabs.github.io/PyAutoEyes/). At publication the dashboard had 322 distinct figure choices, including 97 PyAutoLens figures. The eleven live Pandora PNGs matched the gallery manifest by size and SHA-256. Pandora profiling and inference remain open.

The public panel API merged in [PyAutoLens #890](https://github.com/PyAutoLabs/PyAutoLens/pull/890). The [workspace walkthrough and notebook](https://github.com/PyAutoLabs/autolens_workspace/pull/687) introduce each panel separately on `point_6`: find the family on the sky, rank the contributions, inspect Image 4, and compare all four back-traced images at their common source plane. The final call assembles the same panels into the family subplot. The walkthrough depends on the library release.

## MACS J0416 publication

The scratch review uses all 237 observed positions in 88 knot families and the 222-component [Bergamini et al. model release](https://www.fe.infn.it/astro/lensing/M0416_Bergamini22/). The catalogue uses north/west offsets. All 237 positions fall on the [HST F160W mosaic](https://archive.stsci.edu/pub/hlsp/frontier/macs0416/images/hst/v1.0-epoch2/), registered using the FITS sky coordinates. The review pins the input checksums and preserves the catalogue image IDs.

The overview uses source redshift for colour. The published image-plane offsets from `chires.dat` give an all-image RMS of 0.430″ and place family 101 first by family RMS (1.081″). For the fixed published masses and analytically solved source centres, family 210.4 has the largest PyAutoLens source-plane χ² (11.70). Separate family views show those two diagnostics and exercise the six-image layout on family 14.1. The author approved the catalogue IDs throughout, tighter spacing around the image zooms and the “All back-traced images” panel. The nine figures comprise three source-plane family subplots, four standalone panels for family 210.4, and two comparisons with the published image-plane offsets for families 101 and 14.1. Image 210.4c contributes 9.49 of its family’s 11.70 source-plane χ². Image 101c has the largest published separation in its family at 1.75″. Profiling and inference for this tier remain open.

[PyAutoLens #891](https://github.com/PyAutoLabs/PyAutoLens/pull/891) merged the catalogue-labelled panels. [Gallery #22](https://github.com/PyAutoLabs/autolens_visualization/pull/22) published the producer and nine figures, and [Eyes #38](https://github.com/PyAutoLabs/PyAutoEyes/pull/38) added them to the [live Eyes dashboard](https://pyautolabs.github.io/PyAutoEyes/). At publication the board had 331 distinct figure choices, including all nine under `PyAutoLens → cluster_macs_j0416`. Each live PNG matched its manifest size and SHA-256 and was byte-for-byte identical to the author-approved scratch file.

## Simple profiling

[Profiling #537](https://github.com/PyAutoLabs/autolens_profiling/pull/537) aligns Simple with the reviewed gallery. The simulator and both likelihoods now use the gallery's velocity-dispersion dPIE model, with two main galaxies, ten scaling members and an NFW halo. All five `point_0` observations at z = 1 and both `point_1` observations at z = 2 match the pinned gallery catalogue exactly, including their 0.005″ uncertainties. At the fitted prior medians the back-traced coordinates agree exactly on both source planes for the seven observations and 256 additional test rays.

| Likelihood | First call after compile (ms) | Warm median (ms) | Warm p10–p90 (ms) | Absolute JAX–NumPy log L difference |
| --- | ---: | ---: | ---: | ---: |
| Source plane | 2.67 | 0.518 | 0.467–0.594 | 4.58e-09 |
| Image plane | 13.66 | 8.918 | 8.271–10.401 | 1.75e-10 |

Times are per likelihood evaluation over both families on the local i9-10885H CPU using JAX FP64. Both source centres are solved analytically. The warm median uses five warm-ups and 200 synchronized calls. The earlier three-plus-three `b0` measurements use a different catalogue and parameter vector and are archived separately.

The standard image-plane solver starts at 1″ per pixel on a 100 × 100 grid. It returns four predictions for the five `point_0` observations and two for `point_1`. The second `point_0` observation at (y, x) = (10.362″, 8.143″) lies 2.764″ from its nearest prediction. At the same solved source centre, field size and 0.001″ refinement precision, 0.5″ also misses it. Both 0.25″ and 0.2″ starting grids recover it, at separations of 0.00745″ and 0.00672″ respectively. The standard-grid image-plane time is diagnostic because it measures an incomplete solve.

A paired run then timed the full solved image-plane likelihood at both starting grids. Both runs used the same fitted prior-median mass model, solved source centres, 100″ field width and 0.001″ refinement precision.

| Starting grid | `point_0` matched | `point_1` matched | Warm median (ms) | Warm p10–p90 (ms) | Absolute JAX–NumPy log L difference |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1.0″ · 100 × 100 | 4/5 | 2/2 | 11.778 | 8.840–17.609 | 1.75e-10 |
| 0.25″ · 400 × 400 | 5/5 | 2/2 | 51.101 | 43.292–80.163 | 2.13e-13 |

The 0.25″ grid took 4.34× as long per evaluation as the 1″ control measured alongside it. The 8.918 ms figure above came from a separate run. Each matched image has a distinct prediction within 0.01″, twice the catalogue positional uncertainty. For the second `point_0` observation the nearest prediction moved from 2.764″ to 0.00745″. The comparison covers one fitted mass model and two solved source centres. The results and driver are in [the starting-grid experiment](https://github.com/PyAutoLabs/autolens_profiling/tree/feature/simple-cluster-profiling/results/cluster/image_plane/simple/jax_cpu_na_fp64/local_laptop/experiments/starting_grid_spacing). The profiling solver settings are unchanged in #537. Following the author's 2026-11-26 ruling, phase 3.2 (record `complete/2026/12/cluster-solver-grid-default.md`) chooses the coarsest default grid that recovers every image on each tier and states the per-solve cost of the change. Phase 3.5 (record `complete/2026/12/cluster-pandora-profiling.md`) profiles Pandora and re-times Simple on that grid once #537 merges.

## Certified solver and Pandora profiling (2026-12-09)

The cluster point-solver research has finished. `CertifiedPointSolver` returns every image in the field above its magnification threshold, or raises a flag when it cannot certify a solve. The workspace cluster scripts adopted it in [autolens_workspace #735](https://github.com/PyAutoLabs/autolens_workspace/pull/735). The profiling cluster image-plane cell made it canonical in [autolens_profiling #547](https://github.com/PyAutoLabs/autolens_profiling/pull/547), where it recovers the second `point_0` image of the gallery cluster that the 1″ triangle grid missed. Phase 3.2's starting-grid default therefore no longer decides which images are found. Its issue [autolens_workspace #704](https://github.com/PyAutoLabs/autolens_workspace/issues/704) and branch `feature/cluster-solver-grid-default` were closed as superseded on 2026-12-09 (record `complete/2026/12/cluster-solver-grid-default.md`); the branch stays on the remote.

Phase 3.5 was issued on 2026-12-09 as [autolens_profiling #549](https://github.com/PyAutoLabs/autolens_profiling/issues/549). It profiles both Pandora likelihoods on the laptop CPU with the certified solver. On the author's ruling, the reference point is the gallery starting configuration: the CSV dPIE pair, the NFW halo and all 188 scaling members at a member reference velocity dispersion of 150 km/s. Simple's image-plane row is re-timed with the same solver.

[Profiling #550](https://github.com/PyAutoLabs/autolens_profiling/pull/550) merged on 2026-12-09, the image-plane row as diagnostic on the author's ruling. On the laptop CPU with JAX FP64, Pandora's source-plane likelihood has a warm median of 9.76 ms (p10–p90 7.62–15.34 ms), and the JAX and NumPy log L agree to 8.6e-8. The gallery witness reproduces: `point_6` contributes 14,234.79 to the source-plane χ². The image-plane row is diagnostic only. At the gallery starting model the certified solve flags `point_3` and `point_4`. The NumPy path's fallback certifies both families, but the compiled likelihood returns NaN, so its 378.9 ms median times the fail-closed path. With the certified solver, Simple's image-plane likelihood finds all seven images in 45.66 ms. The triangle solver took 8.92 ms but found only six.

Phase 3.6 ([autolens_profiling #552](https://github.com/PyAutoLabs/autolens_profiling/pull/552), merged 2026-12-09, record `complete/2026/12/cluster-pandora-image-plane-timing.md`) gives Pandora a real image-plane time. On the author's choice, the fallback solver's settings (stop scale ÷ 4, slot rule R7B) run as the primary solver inside JIT. Every family then solves: the warm median is 772.85 ms (p10–p90 642.93–943.34 ms), and the JAX and NumPy log L agree to 2.4e-8. Simple finds all seven images with these settings, at about 1.3–1.9× the default cost in back-to-back controls.

## Slow-path timings (phase 4a, 2026-12-10)

[autolens_workspace_developer #149](https://github.com/PyAutoLabs/autolens_workspace_developer/pull/149) (issue #148, merged 2026-12-11, record `complete/2026/12/cluster-tutorial-timing.md`) times both cluster scripts stage by stage on the laptop CPU with JAX FP64. Its harness runs each script unmodified, and the tables are in `cluster_tutorial_timing/README.md`. Both scripts are slow because of critical-curve figures, not modelling.

- **`simulator.py` (Simple):** the run takes 179.7 s with a warm compilation cache. Its `figures` stage takes about 80%, almost all in `aplt.subplot_tracer`. Each tangential and radial eigenvalue map recomputes the full Hessian. That makes 11 adaptive finite-difference Hessians per figure, each on a 10⁶-point evaluation grid. The JAX solver compiles in 9.4 s, and a warm solve takes 18 to 21 ms.
- **`start_here.py` (Pandora):** the download, loads and first figure take under 5 s, and `ModelPlotter` about 40 s. The fit took 1,089 s when resumed from a converged checkpoint, and it ran past the 30-minute cap cold. Nautilus needed only 7,800 likelihood calls, about 2 s of compute. Inside the fit, critical-curve Hessians take 457 s and JAX tracing about 300 s. The closing result figures did not finish within the cap. Extrapolated, they would take about 3.5 h.

Phase 4b (record `complete/2026/12/cluster-critical-curve-speed.md`) listed the candidate fixes. The recommended one computes one Hessian per figure in PyAutoGalaxy `LensCalc`. The author chooses the fix.

## Answers from the human
- Q50 (2026-12-10, ruling claimed, shift 2026-12-06-pm): (a) resolved: certified-point-solver is no longer claimed in active.md.
- Q32 (2026-12-10, ruling unattended, shift 2026-11-26-pm): (b) keep for an attended session: cluster_usability is the epic ledger; its phases come in through the epic (phase 4b waits on the human's critical-curve fix choice).
- Q33 (2026-12-10, ruling human-required, shift 2026-11-26-pm): (b) keep for an attended session: cluster_usability is the epic ledger; its phases come in through the epic (phase 4b waits on the human's critical-curve fix choice).
- Q34 (2026-12-10, ruling no-lane, shift 2026-11-26-pm): (b) keep for an attended session: cluster_usability is the epic ledger; its phases come in through the epic (phase 4b waits on the human's critical-curve fix choice).

## One Hessian per figure (phase 4b, 2026-12-11)

The author chose fix 1 of the 4b draft. [PyAutoGalaxy #843](https://github.com/PyAutoLabs/PyAutoGalaxy/pull/843) changes the NumPy eigenvalue maps to take convergence and shear from a single Hessian. A `LensCalc` also keeps the last Hessian it computed on an evaluation grid. The new plot helper finds the critical curves and caustics from one `LensCalc`. [PyAutoLens #917](https://github.com/PyAutoLabs/PyAutoLens/pull/917) points the overlay at that helper. JAX paths are unchanged.

One `subplot_tracer` now computes 2 Hessians instead of 11. Simple's figure went from 245 s to 44 s and Pandora's from 2183 s to 264 s, and every array, curve, caustic and PNG is bit-identical (671 checks on Pandora). The cluster simulator went from 232 s to 71 s with byte-identical outputs.

The cold Pandora tutorial fit now finishes in 1351 s, within the 30-minute cap. Part of that gain is a faster JAX compile, 162 s against 324 s in 4a, which 4b does not touch. The closing result figures still did not finish within the cap; seven are extrapolated at about 28 min, against 3.5 h before. Evidence: `Science/scratch/cluster_usability_timing/p4b/`. Phase 4c (`complete/2026/12/cluster-script-timings.md`, merged 2026-12-11) moved the run times into autolens_profiling and Pulse; on RAL CPU the cached tutorial fit takes 1005 s and the result figures are still capped, with 75 `LensCalc.hessian_from` calls costing 1191 s.

### 2026-12-13 — item 5, first cut: autolens_inference#85

- Simple converges in both planes on the laptop and recovers the truth (source ~2 min, image ~5 min per seed).
- Pandora source plane does not converge: seeds disagree and parameters sit on x5 prior-box edges; `main_0` loses its mass to the members. Unverified reading: the 11-parameter cell (fixed host mass, fixed member scalings) is too rigid for Abell 2744. Next for Pandora is a model decision (free host mass?), then a re-run.
- Pandora image plane is not laptop-sized (9,050 calls in 90 min, far from converged). First flag rate in a real fit: 19% of calls flagged, the fallback rescued 63% of those, 7% of all calls resampled. Measured before the local refinement (`complete/2026/12/certified-solver-local-refinement.md`); the rate after it is not measured in a fit.
- New item: Pandora post-fit visuals take ~30 min per run against 4-8 min of sampling.
- MACS J0416 is still refused by the inference family; porting it and sizing its source plane is a follow-up.
- 2026-12-17: autolens_inference#85 merged (record `complete/2026/12/cluster-inference-tiers.md`). The MACS port and sizing and the Pandora model decision are re-filed as `draft/feature/autolens/cluster_usability_p5b_macs_and_pandora_inference.md`.


### 2026-12-23 — certified solve run times: PyAutoLens#969

- On an A100 with refinement on: Pandora 2.6 ms per model, MACS J0416 0.12 s per call at 88 families (12 CPUs: 7.6 s). The human ruled to skip cheaper sampling settings. Record: `complete/2026/12/certified-solve-speed.md`.
- Compile time was the next cost: same-type dPIE deflections are now batched (PyAutoGalaxy#907 and PyAutoLens#973, merged 2026-12-24, `complete/2026/12/cluster-stacked-deflections.md`). The speed-up on RAL is not read yet: `draft/research/autolens/cluster_stacked_deflections_ral_timings.md`.
- 2026-12-30: PyAutoLens#997 and #998 evaluate only the solver's live cells (`complete/2026/12/certified-solver-live-cells.md`). On four CPU cores the Pandora solve fell from 210 to 38 ms. Not timed on a GPU: `draft/research/autolens/certified_solver_live_cells_gpu_timing.md`.
