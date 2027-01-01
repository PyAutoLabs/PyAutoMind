# Charge unseen images by detectability, not distance

> **Corrected by the review of 2027-01-01 ([image_count_epic_surveys/00_review.md](image_count_epic_surveys/00_review.md)). Where the two disagree, the review wins.** The text below is the report as first written. Superseded statements:
>
> 1. **"Add the detection likelihood as an opt-in class" (steps 3 and 6).** Superseded: `PairRepeat` with unmatched images charged −ln(1 − p) gives the same results in these experiments and is far smaller to build. The full matching sum is needed only where position errors approach the image separations (clusters).
> 2. **The factor p_j on matched images, and "μ_lim = 0.5 if unknown".** Superseded: together they charge an observed faint image for existing and pull ordinary lopsided doubles off. No matched factor, and no absolute default limit.
> 3. **"Solver limit about 0.02".** Not enough: with the workspace's 0.2″ starting grid the triangle solver misses faint images whatever its threshold.
> 4. **The 0.5 solver threshold is unsafe for observed images below 0.5, not just with two galaxies.** An isothermal lens has such an image in every double with a flux ratio above 5:1.
> 5. **"Never rejected the true model".** True, but the test could not fail: the largest charge per unseen image is 4.6 and rejection needs 13.
> 6. **The marginalisation term.** Dropping it from `FitPositionsSourceSolved` alone makes it disagree with the free-centre class, and it is not negligible for doubles.

**Replace the distance and counting penalties with a detection likelihood: an unobserved model image costs −ln(1 − p), where p is the probability that your data would have shown it, and an observed position with no model image pays a steep cost that still slopes towards the solution.** In 120 mock data sets this form never rejected the true model when a real image was unobserved. `PairRepeat`, at its default policy, rejected it in all 40 such cases ([tables](image_count_epic_surveys/experiments/tables.md)). `PairAll`, the current default, also never rejected it, but charges only about 0.9 to 1.4 in ln L for extra images however bright they are, so doubles near a caustic keep on average 37% posterior probability on the wrong image number. My recommendation is to keep `PairAllSolved` as the default for now, add the detection likelihood as an opt-in class, and switch only after the tests listed below. Extended-source fits should get no count term, only `PositionsLH` plus a check for extra images after the fit. No option tested handles a spurious observed position reliably. A spurious-position term rescues free-centre quads, but it fails for most doubles and for solved centres, and it stopped all 21 blind searches from reaching the truth. The evidence covers isolated galaxy-scale lenses at one noise level with no nested sampler, so everything said here about clusters, fluxes, delays and multi-plane lenses is inference.

Evidence labels used throughout: **tested** means the numerical experiments (10 lenses per scenario, σ = 0.005″); **published** means a cited paper or code; **auditor only** means reproduced once by the code audit and not checked again; **inference** means reasoning that nobody has run.

## Today's classes fail in opposite directions

`PairRepeat` charges an unmatched model image ½(d/σ̄)², where d is its distance to the nearest observed position ([pair_repeat.py](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/point/fit/positions/image/pair_repeat.py#L200-L240)). That distance says nothing about whether the image should have been seen. `PairAll` charges N ln((n+1)/n) for N observed and n model images, the same for a brilliant image and an invisible one ([pair_all.py](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/point/fit/positions/image/pair_all.py#L235-L270)). Hungarian pairing charges nothing, and source-plane fits never look.

Each cell gives data sets in which the truth is rejected (ln L more than 13 below the best model), then the mean posterior probability of a wrong image number. All rows are **tested** ([tables](image_count_epic_surveys/experiments/tables.md)).

| Data | `PairAll` | `PairRepeat` default | `PairRepeat` "ignore", Hungarian, source plane | Detection | Detection + spurious term |
|---|---|---|---|---|---|
| Clean quad, or quad just inside a caustic | 0/20; 0.00 | 0/20; 0.00 | 0/20; 0.00 | 0/20; 0.00 | 0/20; 0.00 |
| Clean double | 0/10; 0.10 | 0/10; 0.01 | 0/10; 0.25 | 0/10; 0.00 | 0/10; 0.01 |
| Double just outside a caustic | 0/10; 0.37 | 0/10; 0.00 | 0/10; 0.68 | 0/10; 0.00 | 0/10; 0.01 |
| Quad with one real image unobserved | 0/20; 0.00 | **20/20** | 0/20; 0.00 | 0/20; 0.00 | 0/20; 0.00 |
| Two-galaxy lens, faint real image unobserved | 0/20; 0.12–0.14 | **20/20** | 0/20; 0.17–0.23 | 0/20; 0.04–0.10 | 0/20; 0.04–0.10 |
| Two-galaxy lens, faint image observed | 0/20; 0.02–0.18 | 0/20; 0.02–0.09 | 0/20; 0.02–0.32 | 0/20; 0.02–0.13 | 0/20; 0.02–0.13 |
| Quad plus a spurious position | **10/10** | **10/10** | **10/10** | **10/10** | 0/10; 0.00 |
| Double plus a spurious position | **10/10** | **10/10** | **10/10** | **10/10** | **6/10**; 0.10 |

Three points follow. First, the choice barely matters for clean quads, whose eight numbers already fix the model. It matters for doubles, three-image data, two-galaxy lenses and bad data. For doubles near a caustic, the Einstein-radius width falls to 0.23 of its "ignore" value with the detection likelihood, against 0.72 with `PairAll` ([widths](image_count_epic_surveys/experiments/widths.md)).

Second, 0/10 excludes only failure rates above about 26% at 95% confidence. The 40/40 failure of `PairRepeat` is strong evidence; the successes are weaker.

Third, **the solver threshold must not double as the detection limit**. With `PairAll` and a solver limit of |μ| > 0.5, the truth was rejected in all 20 data sets (10 doubles, 10 quads, all two-galaxy lenses) where an image of |μ| = 0.1–0.5 *was* observed, because the solver had deleted the image that explains it ([tables](image_count_epic_surveys/experiments/tables.md)). The workspace point-source scripts now pass exactly that value ([modeling.py](https://github.com/PyAutoLabs/autolens_workspace/blob/main/scripts/point_source/modeling.py), [coordinator check 5](image_count_epic_surveys/coordinator_checks.md)). It is safe only when every observed image is brighter than 0.5 in the model. The text of `fit.py` and `modeling.py` tells users to lower it for fainter observed images.

## The proposed likelihood is a sum over partial matchings

The base is the standard multi-object tracking likelihood ([Vo et al.](https://arxiv.org/abs/1506.00821)), specialised to lensing. Data are d_i with errors σ_i; the model images are θ_j with magnifications μ_j.

```
L = Σ_A  Π_{(i,j) in A} p_j N(d_i; θ_j, σ_i)      matched pairs
       × Π_{j not in A} (1 − p_j)                 model images with no datum
       × Π_{i not in A} u_i                       data with no model image

N(d; θ, σ) = exp(−|d − θ|² / 2σ²) / (2πσ²)
p_j = v_j p_max / [1 + (μ_lim / |μ_j|)^k]
u_i = ε N(d_i; nearest θ, σ_i) + κ_i
```

A runs over every one-to-one pairing, including partial ones. The sum needs no Hungarian step. With F₀(∅) = 1, loop over model images:

```
F_j(S) = (1 − p_j) F_{j−1}(S) + Σ_{i in S} p_j N_ij F_{j−1}(S without i)
L      = Σ_S F_m(S) Π_{i not in S} u_i            S = subset of data already matched
```

This matches a literal sum over pairings to 1e-15, and the JAX and NumPy versions agree to 8e-16 ([check](image_count_epic_surveys/experiments/check.txt), [JAX log](image_count_epic_surveys/experiments/jax_log.txt)). Up to about six observed images its cost is negligible beside the roughly 1.8 ms lens-equation solve. At eight it reaches 0.6 ms on 40 image rows, or 0.13 ms if only the eight brightest are kept, and it roughly doubles per further datum ([cost](image_count_epic_surveys/experiments/cost.csv)). If you truncate, also keep the images nearest each datum, so that a faint match is not lost (inference).

**An extra image costs almost nothing when faint and saturates when bright.** With the defaults, the cost in ln L is 0.002 at |μ| = 0.2 μ_lim, 0.06 at 0.5, 0.68 at 1, 2.7 at 2 and 4.6 well above the limit. A bright unseen pair therefore costs 9.2. An unmatched datum keeps the full quadratic pull to its nearest model image and pays a further −ln ε = 6.9.

| Parameter | Suggested default | Status |
|---|---|---|
| p_max, best detection probability | 0.99 | **Tested** at 0.9, 0.99 and 0.999. All rank correctly without a spurious point. "Safe", not "best" |
| μ_lim, magnification at half detection | Your data's real limit; 0.5 if unknown | **Tested** at 0.1, 0.5 and 1.0. The value 0.5 is judgement and depends on source flux |
| k, slope of the limit | 4 | **Tested** at 2, 4 and 8 with no change. Equivalent to about 0.5 mag of flux scatter (my conversion) |
| ε, unmatched-datum factor | 1e-3 | Judgement; only 0 and 1e-3 were run |
| κ, spurious positions per arcsec² | 0 (off). Option: 0.01 / field area | **Tested** at 1.6e-4, 1e-3 and 1e-2. The largest is too permissive |
| Broad match component | Off | One setting **tested** (5%, 0.5″); it fattens tails |
| σ, position error | Measurement and model error in quadrature | Only 0.005″ tested. Judgement: model error 5–10 mas for galaxies, 0.3–0.5″ for clusters |
| v_j, visibility (0–1) | 1 | Untested. Set to 0 outside the field, under bright galaxies, or for a transient image not yet arrived |

The research notes disagree on two of these. The statistical derivation recommends both on by default: κ keeps the likelihood finite and properly normalised, and the broad component restores a pull at a distance. The experiments show κ breaks blind searches, and that the broad component widens the posterior standard deviation 6.8 times when a bright image is missing ([widths](image_count_epic_surveys/experiments/widths.md)). I follow the experiments. The price is that the ε term is not part of the exact derivation. Its leak in normalisation is about ε per model image, which is negligible (my estimate).

### Specify the limit as flux, evaluate it as magnification

A magnification cut has no fixed meaning. A limit of |μ| = 0.5 is a flux ratio of 5% if the brightest image has |μ| = 10, and 0.5% if it has 100 ([coordinator check 5](image_count_epic_surveys/coordinator_checks.md)). **Physically the flux ratio is the right quantity; numerically only the magnification form has been tested.** They are the same formula once μ_lim is converted, so let users give either one:

- **Fluxes available:** μ_lim = f_lim / F_s, where F_s is the median of f_i/|μ_i| over the observed images.
- **Only a flux-ratio depth R known:** μ_lim = R |μ_ref|, with μ_ref evaluated at the *observed* brightest image.
- **Neither:** μ_lim = 0.5, stated in the output.

Do not use the model's largest |μ| as the reference. It diverges near a caustic, which would make every extra image "undetectable" and reward such models (inference).

Judgement values for R, anchored on published depths but not themselves published, are 0.01 for an HST quasar clear of the lens, 0.05–0.1 within about 0.3″ of the lens centre, 0.03–0.1 from the ground, and 0.003–0.005 for survey-depth radio data ([image-visibility note, section 8](image_count_epic_surveys/why_images_go_missing.md)). Clusters have no universal value; use the magnitude limit against each source's brightest image.

**When unsure, set the limit too bright rather than too faint.** At μ_lim = 0.1, unseen images that really had |μ| = 0.15–0.5 pushed the satellite radius off by 1.7–2.8 posterior standard deviations rms, or 3.0–3.8 with `PairRepeat`. At 0.5 the offsets were 0.8 and 1.8, against 0.8 and 1.3 when extra images are ignored ([widths](image_count_epic_surveys/experiments/widths.md)). One published analysis did reject images above |μ| = 0.1, and its results held for cuts from 0.1 to 1.5 ([Ecker et al.](https://arxiv.org/abs/2602.16620)), but that cut was calibrated by injection for that source. The soft edge is also physical: a microlensed saddle image can spend half its time more than 1 mag fainter than predicted ([Schechter & Wambsganss](https://arxiv.org/abs/astro-ph/0204425)).

## Slope during the search, bounded cost at the end, no hard cut on extras

Published practice conflicts. glafic returns a flat χ² = 1e30 for a wrong count ([opt_point.c](https://github.com/oguri/glafic2/blob/main/opt_point.c)). Lombardi (2026) says to reject a model when an observed image has no counterpart ([paper](https://arxiv.org/abs/2612.02902)). UltraNest's own warning advises making the likelihood rise towards the good region ([integrator.py](https://github.com/JohannesBuchner/UltraNest/blob/master/ultranest/integrator.py)). The conflict resolves once the two errors and the two stages are separated.

**Too few images: slope always, never a floor.** For the final posterior, a steep slope and a rejection both give zero weight, so Lombardi's rule and mine agree there. During the search they differ. In a toy problem whose valid region filled 0.05% of the prior, a floor or −inf cost Nautilus about 106,500 calls against 7,900 for a slope, and two of three dynesty runs on a flat floor stopped on it ([inference note, Q1](image_count_epic_surveys/inference_and_other_fit_types.md)). Replace the present 1e4″ no-image floor with one that depends on the source-plane scatter of the observed positions, which is always defined (inference).

**Too many images: bounded cost always, never a hard cut.** Nature does hide images, so a hard cut, or a cost in the thousands, removes the truth whenever the detection limit is slightly wrong. A bounded cost has a stated meaning, so the evidence stays interpretable.

**Compare evidences only between runs with the same count rule, detection limit, mask and position threshold.** Changing any of them changes ln Z.

| Search | What to do | Basis |
|---|---|---|
| Nautilus | Use the detection likelihood throughout with κ = 0. If it stalls, pre-search with `PairAll` or the source plane | Inference; no nested run was made with it |
| dynesty, UltraNest | The same. Avoid flat floors; dynesty stops if all live points tie | Toy test and code reading |
| emcee, zeus | Start walkers from a finished search with the right image number. A step of Δ is crossed with probability about e^−Δ | Inference |
| HMC / NUTS | Use inside one image-count region only. Gradients are finite, but give no warning of the 9.2 step at a fold. Prefer nested sampling near a caustic | Gradients **tested** on a clean quad; the rest is inference |
| Gradient optimiser | Many starts, source plane first, then the detection likelihood. Do not rely on it for clusters, where gradient searches missed the truth on every objective tried and Nautilus recovered each | [Profiling campaign](https://github.com/PyAutoLabs/autolens_profiling/blob/main/wiki/campaigns/point_source_defaults_campaign.md) |
| Differential evolution and similar | Works from blind starts with κ = 0. With κ on, anneal σ from about 0.2″ | **Tested**, 3 lenses per scenario |

In blind differential-evolution runs without a spurious position, the detection likelihood reached the truth in 15 of 18 and `PairAll` in 17 of 18 ([blind runs](image_count_epic_surveys/experiments/blind.md)). That is too few runs to separate them.

## What to keep, change or drop, fit by fit

| Fit type | Recommendation | Existing behaviour | Basis |
|---|---|---|---|
| Image-plane `PairAll`, `PairAllSolved` | Stay as default until the tests pass, then become the search and fallback option | **Keep**; fix the overflow | **Tested** |
| Image-plane `PairRepeat`, `PairRepeatSolved` | Charge unmatched images −ln(1 − p_j) in place of (d/σ̄)² | **Change** the default policy; **drop** `"penalize"`; **keep** `"ignore"` | Failure **tested**; the replacement was not run in this class |
| Image-plane pair (Hungarian) | Diagnostics and comparison only. Extra images are free and it cannot run under JAX | **Keep**, stop recommending | **Tested**; the JAX failure is auditor only |
| Source plane, free centre | Use for searching. Then solve once at the source centre and either refit in the image plane or multiply by Π(1 − p_k) for unmatched images | **Keep**; **add** the check | Blindness **tested**; the added term is inference |
| Solved source centres | Same rule as the free-centre version. Switch to a free centre if any position is doubtful | **Keep**; review the marginalisation term | **Tested** |
| Fluxes | No count penalty here. Use fluxes to set μ_lim. If they later enter the matching, do not also multiply by p_j for the same data | **Keep** evaluation at observed positions; **change** the silent dropping of fluxes | Inference; double-counting rule from [Loredo](https://arxiv.org/abs/astro-ph/0409387) |
| Time delays | No count penalty here. Set v_j = 0 for images not yet arrived or already faded | **Change** the default to `FitTimeDelaysSolved` | Inference, plus an auditor-only test |
| Clusters, many sources | Sum the detection likelihood over sources, with a separate limit and visibility mask per source and σ that includes model error | **Keep** source-plane search then image-plane check; **drop** any all-counts-correct gate | Inference |
| Parametric extended source, imaging or interferometer | No count term: pixels or visibilities already charge a visible extra image. Check the best fit on an unmasked grid | **Keep** `PositionsLH` as a ramp | Published practice and inference |
| Pixelized source, imaging or interferometer | As above. Start from a parametric fit and inspect the source for detached clumps | **Keep** `PositionsLH` compulsory | Published practice and inference |
| Joint point plus imaging | One count term per source, on the point factor only. Turn it off if the point images are themselves modelled in the pixels | **Keep** the plain sum of factors | Inference |
| Double source plane, multi-plane | Same likelihood, with images and μ computed for each source's own plane | **Fix** `plane_redshift` | Inference; not run |

**Source-plane fits** are safer against missing images than extra ones. If the traced positions agree tightly, each observed position is an image, except near a caustic. Nothing constrains images elsewhere. Lombardi (2026) finds that half of the badly failing families involve a changed image count, "which no local measure can anticipate" ([paper](https://arxiv.org/abs/2612.02902)). A coarse triangle map is a cheap screen but not a verdict: 100×100 cells gave the right count for 94% of sources in one simple lens ([inference note, Q2](image_count_epic_surveys/inference_and_other_fit_types.md)).

**Clusters** need bounded terms because one failed source otherwise decides the fit. If each of 40 correct families passed a count test 95% of the time, all would pass only 13% of the time. Position error is set by the model: published rms values run from about 0.3″ to 1″ against roughly 0.05″ measurement error ([Chirivì et al.](https://arxiv.org/abs/1706.07815), [Richard et al.](https://arxiv.org/abs/2009.09784)). Unseen counter-images are routine, and cluster modellers already excuse them when they are faint, contaminated by a galaxy or outside the field ([Richard et al.](https://arxiv.org/abs/2009.09784)). The mask v_j makes that practice explicit. For a source with more than about 10 observed images, use an approximation such as splitting well-separated groups.

**Fluxes and delays** are evaluated at the observed positions, so they score the same whether the model has two images or five. That is acceptable as long as the position term alone carries the count, and it keeps them smooth. `FitTimeDelays` is the weaker default because it subtracts the earliest delay from data and model separately, so one false image can change the reference: in the audit a single false position moved its ln L from −0.9 to −98,638, against −20,806 for the solved version ([audit, section 2](image_count_epic_surveys/pyautolens_audit.md), auditor only).

**`PositionsLH`** constrains whether observed positions share a source. It says nothing about where else that source appears. It remains essential, because without prior information 99 of 100 blind pixelized fits landed on under- or over-magnified solutions ([Maresca et al.](https://arxiv.org/abs/2012.04665)). Keep the published recipe of three times the previous separation with a 0.2″ minimum ([Etherington et al.](https://arxiv.org/abs/2202.09201)), and confirm that no final samples sit at the threshold. For gradient searches, replace the switch at the threshold with a smooth hinge (inference). A tight mask can hide an extra image, which is why the unmasked check matters ([Nightingale & Dye](https://arxiv.org/abs/1412.7436)). For an interferometer, the equivalent blind spot is anything outside the real-space mask (inference; no note tested this).

**Joint fits** should charge each fact once. Positions measured from the same pixels belong in a loose threshold, not a second full-precision likelihood. If the point source is masked, subtracted or observed at another wavelength, the pixels do not carry the count and the point factor must.

**Every fit should end with the same report:** all images of the best-fit source on an unmasked grid, the count difference per source, the predicted flux of each extra, and the fraction of posterior samples with the right count. Below about 90%, refit rather than re-weight; that figure is judgement.

## What this does not handle

**A spurious observed position.** With κ = 0 the detection likelihood fails exactly as the current classes do. The optional κ is a partial cure:

- **Quads, free centre:** 0/10 truths rejected with κ on.
- **Doubles:** 6/10 rejected. This is a real ambiguity, since a quad with one unseen image also explains three points. The quad often wins on best fit but not on evidence (0.10 probability of too many images). Report both models and compare evidence.
- **Solved centres:** 5/10 quads and 10/10 doubles rejected even with κ on, because the false point drags the solved centre before any matching happens ([tables](image_count_epic_surveys/experiments/tables.md)).

My suggested workflow is to fit with κ = 0, refit leaving out each doubtful position, then rescore with a free centre and κ on. Giving κ only to positions you doubt would keep the pull from the trusted ones, but this is untested.

**Starting models far from the truth.** With κ on, a datum more than about 6σ from any image is treated as spurious and its pull vanishes: 0 of 21 blind runs reached the truth, and the gradient was zero for 152 of 300 test models. The broad component raised this to 6 of 21. Annealing σ gave 6 of 15 with κ alone and 11 of 15 with both ([blind runs](image_count_epic_surveys/experiments/blind.md), [JAX log](image_count_epic_surveys/experiments/jax_log.txt)). So κ belongs in a second stage. Even with κ = 0, a model with no images still meets the flat floor until that is replaced.

**Other limits:**

- **Merging pairs.** Two images closer than the resolution appear as one blend. Nothing here models that, and the step at a fold remains.
- **Several unseen bright images.** Two cost 9.2, which was not tested as a true scenario.
- **Wrong mass profile.** Every test fitted the true profile family. Real misfits move images by many σ, so σ must include model error.
- **Images the solver misses.** The likelihood trusts the solver. A coarse grid that loses a real image makes the model look wrong.

## Build it in stages, and gate each default change

| Order | Change | Must pass first |
|---|---|---|
| 1 | Fix the bugs below. Warn when the model puts an observed image below the solver threshold | Unit tests; unchanged values elsewhere |
| 2 | Add the end-of-fit image-count report to every fit type | No likelihood change, so only correctness on mocks |
| 3 | Add the detection likelihood as opt-in classes (free and solved centre), κ = 0, solver limit about 0.02 | Tests A |
| 4 | Run the validation campaign | – |
| 5 | Change the `PairRepeat` default policy to −ln(1 − p_j) | Tests A and B, run in that class |
| 6 | Make the detection likelihood the galaxy-scale default | Tests A to D |
| 7 | Add the flux-based limit, visibility mask, source-plane extra-image term and cluster use | Test E |
| 8 | Offer κ as a documented second-stage option | Test F |

The pass marks are judgement.

- **A. Exactness.** Agreement with a brute-force sum for 0–5 data and 0–5 images, padding invariance, NumPy equal to JAX, and finite forward *and* reverse gradients with zero images.
- **B. Ranking.** Repeat the 12 scenarios with at least 50 lenses each at σ = 1, 5 and 50 mas, adding shear, cored lenses, two unseen bright images and a mismatched mass profile. Require no rejected truths outside the spurious scenarios; 0/50 bounds the failure rate below 6%.
- **C. Calibration.** Simulation-based coverage of posterior widths for quads, doubles and near-caustic sources.
- **D. Real search.** Nautilus from broad priors, against `PairAllSolved`, comparing recovery, evidence and number of calls. Allow at most about twice the calls.
- **E. Wider data.** Mock clusters with at least 20 sources, undetected counter-images and one misidentified image, checking that no single source sets the ranking. Also mocks with fluxes, delays and two source planes.
- **F. Spurious positions.** Finish the August spurious-position runs, which did not complete in 8 hours for either class ([campaign](https://github.com/PyAutoLabs/autolens_profiling/blob/main/wiki/campaigns/point_source_defaults_campaign.md)), using the two-stage procedure.

If you want one small change before the new class exists, tell users to set `PairRepeat` to `"ignore"`. Raising its limit to 0.5 fixed the two-galaxy cases but still failed 20/20 on quads with an unseen image.

## Related but separate: a marginalisation bias and code bugs

**The solved source-plane class carries a term that recent work says to drop.** `FitPositionsSourceSolved` adds −½ ln[det(ΣW)/(2π)²], following Lombardi (2024) ([separations.py](https://github.com/PyAutoLabs/PyAutoLens/blob/c87ca7e3f/autolens/point/fit/positions/source/separations.py)). Lombardi (2026) corrects that advice: a broad source-position prior that ignores the lens penalises magnification and breaks the mass-sheet degeneracy. The bias averages about 0.5 posterior half-widths in mock clusters and grows as (σ/θ_E)√K for K families ([paper](https://arxiv.org/abs/2612.02902), [coordinator checks 1–2](image_count_epic_surveys/coordinator_checks.md)). For *fixed* errors the remedy is the profile likelihood, which is the same expression without the term. If σ is fitted, use the paper's full contrast likelihood instead.

The cluster examples use this class, so test the change there first. The scaling suggests a negligible effect for one galaxy-scale source (σ/θ_E of order 0.003). Two consequences go beyond the coordinator's checks and are my reading. `FitFluxesSolved` has a similar term that depends on the model magnifications, so it deserves the same review; the term in `FitTimeDelaysSolved` depends only on the noise and is a harmless constant. One of the research notes also suggests adding a similar term to image-plane solved fits; given the 2026 result, do not.

| Bug | Effect | Status |
|---|---|---|
| `PairAll` forms n ** N as an integer | Wrong values from n = 5, N = 28; n = 8, N = 22 gives 0. Use N ln n | [Coordinator verified](image_count_epic_surveys/coordinator_checks.md) |
| `image_plane_multiple_image_positions` drops `plane_redshift` in the single-image recovery | Double-source-plane positions come from the wrong plane | [Coordinator verified](image_count_epic_surveys/coordinator_checks.md) (code read) |
| Failed recovery returns (1,1) twice | `PositionsLH` is then zero for every model | Auditor only |
| Default classes drop fluxes with no message | `PointSolved` with `FitFluxes` gives `flux = None` | Auditor only |
| Reverse-mode gradient with no images | NaN | Auditor only |
| `PairRepeat` penalty uses the mean noise | One noisy image weakens the penalty for all | Auditor only |
| `PairAll.residual_map` with unequal counts | Raises an error | Auditor only |
| `PairRepeat` and Hungarian use a 1D normalisation for a 2D distance | ln L and evidence are not comparable across classes | Auditor only |
| Solver and filter thresholds are both 0.1 | `"magnification_filter"` equals `"penalize"` | Auditor, and seen in the experiments |

The auditor-only entries are in the [audit, section 7](image_count_epic_surveys/pyautolens_audit.md). On normalisation the notes conflict: the experiments say `PairAll` uses a 1D constant. That holds for its `chi_squared` alone. The full `log_likelihood` adds the other half, so the audit is right that `PairAll` is normalised in 2D.

## Conclusion

The image count is not a separate constraint to be weighted. It is ordinary data with a detection probability, and once written that way the penalty size stops being a tuning choice. The quantity that needs care moves to the detection limit, which observers can measure by injecting fake images. That makes a per-dataset limit more valuable than any further refinement of the pairing scheme.

The harder open problem is the spurious position. For a double, no likelihood can separate "one false point" from "one unseen image"; only deeper data, colours or spectra can. The library's most useful contribution there is to report the ambiguity rather than return one confident model.
