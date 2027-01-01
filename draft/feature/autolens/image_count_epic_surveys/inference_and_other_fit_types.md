# Image-count penalties: interaction with the search, and fits that never solve for the model's images

Conventions. "Cited" = read in the paper or source code linked. "Inference" = my reasoning. "Test" = a small numerical experiment I ran for this note (set-up given in the text; toy problems, few seeds, so indicative only). Local PyAutoLens/PyAutoFit statements were read from the checkouts in /home/user (PyAutoLens cf2745f2c, 2026-12-30). N_obs / N_pred = observed / predicted image number; lnL = log likelihood; σ = position error.

## Q1. How do count penalties interact with samplers and optimisers?

### Takeaway
A jump in the likelihood is harmless to nested sampling; a constant floor is what hurts, because it carries no information on where the good region is. Rejecting a model (-inf) is equivalent to a prior cut, and the evidence then depends on whether that cut is counted as prior or as data. Make "bad" regions slope toward good ones, and keep the slope the same in every model being compared.

### Cited Findings
**Plateaus versus cliffs**
- Skilling's original nested sampling paper already separated "cliffs" (deemed non-problematic) from "plateaus" (problematic) — [Schittenhelm & Wacker 2020](https://arxiv.org/abs/2005.08602), who prove that the standard uniform-volume assumption fails when a plateau has non-negligible prior mass. (Version 2 of the paper lists the first author as Doris Schneider; other papers cite it as Schittenhelm & Wacker.)
- With a plateau, ordinary nested sampling underestimates volume contraction and so overestimates the evidence. For a zero-likelihood plateau filling a fraction f of the prior, the error is Δln Z = -ln(1-f) - f; f = 2/3 gives about 0.43 — [Fowlie, Handley & Su 2020](https://arxiv.org/abs/2010.13884).
- When a plateau is only at zero likelihood, parameter posteriors are unaffected; only the evidence is — [Fowlie et al. 2020](https://arxiv.org/abs/2010.13884).
- Fix: remove all q tied live points one by one without replacement, then top up. It can be applied afterwards to MultiNest and PolyChord chains with `anesthetic`. Importance nested sampling is not affected, because it does not use the statistical volume estimate — [Fowlie et al. 2020](https://arxiv.org/abs/2010.13884).
- The worst case has no fix: if no live point lands above the plateau, the live points "provide no clues about the presence or location of the peak", which "would affect all NS variants known to us" — [Fowlie et al. 2020](https://arxiv.org/abs/2010.13884).
- Random tie-breaking of the plateau can make ellipsoidal samplers (MultiNest) shrink onto a sub-region of it and give faulty evidences — [Fowlie et al. 2020](https://arxiv.org/abs/2010.13884).

**What current codes do** (source read December 2026)

| Code | Treatment | Source |
|---|---|---|
| Nautilus 1.0.x | Skips a plateau if enough points lie above it; does not zoom in if nothing lies below it. Evidence from importance weights, not statistical shrinkage | [sampler.py](https://github.com/johannesulf/nautilus/blob/main/nautilus/sampler.py), [CHANGELOG 1.0.2](https://github.com/johannesulf/nautilus/blob/main/CHANGELOG.md), [Lange 2023](https://arxiv.org/abs/2306.16923) |
| dynesty 3.x | Has a plateau mode with the corrected volume step. Treats -inf specially at start-up: keeps drawing until enough finite points exist and corrects the initial volume. **Stops** if all live points tie | [sampler.py](https://github.com/joshspeagle/dynesty/blob/master/py/dynesty/sampler.py) |
| UltraNest 4.x | Shrinks without replacement in a plateau (cites Fowlie+2020); widens the initial live set up to a cap (50,000) | [integrator.py](https://github.com/JohannesBuchner/UltraNest/blob/master/ultranest/integrator.py) |
| MultiNest, PolyChord | `logZero`: any lnL below it is treated as zero prior | [Fowlie et al. 2020](https://arxiv.org/abs/2010.13884) |

- (Fowlie's 2020 table lists dynesty 1.0.0 as not handling plateaus. That is out of date for dynesty 3.x.)
- UltraNest's own warning text gives the best-practice advice directly: avoid the plateau by "making the loglikelihood increase towards where the good region is", e.g. return `-1e300 * (violation)` rather than `-1e300` — [UltraNest integrator.py](https://github.com/JohannesBuchner/UltraNest/blob/master/ultranest/integrator.py).

**Hard rejection and the evidence**
- Setting the likelihood to zero or the prior to zero gives the same posterior but different evidences and Bayes factors: it decides between p(D | M, U) and p(D, U | M), where U is the "unphysical" fact. Both are legitimate: one treats U as background knowledge, the other judges the model by its ability to predict U — [Fowlie et al. 2020](https://arxiv.org/abs/2010.13884).
- In lensing the normalisation matters for parameters too. With a fixed uniform source prior, models with a larger quad-caustic area are favoured, even though wrong-count models already have zero likelihood. In a positions-only quad the median slope came out 2.06 against a true 2.00; normalising the prior by the quad area A_quad restored 2.00. The bias fades when the data constrain the lens well — [Sonnenfeld 2024](https://arxiv.org/abs/2406.17027).

**Gradient methods**
- At a discontinuity the leapfrog integrator misses the instantaneous change and makes an unbounded energy error that does not shrink with step size — [Nishimura, Dunson & Lu 2017](https://arxiv.org/abs/1705.08510). Their Discontinuous HMC handles jumps exactly with a Laplace momentum and coordinate-wise updates.
- GIGA-Lens handles multimodality with multi-start gradient descent, then variational inference, then HMC — [Gu et al. 2022](https://arxiv.org/abs/2202.07663). The Carousel Lens analysis adds parallel tempering, with chains at inverse temperature β ≤ 1 — [2602.16077](https://arxiv.org/abs/2602.16077).
- Gravity.jl offers HMC/NUTS, parallel tempering and nested sampling, recommending the last two for multimodal posteriors — [Lombardi 2024](https://arxiv.org/abs/2406.15280).

**How lens codes set the penalty**

| Code | Too many | Too few | Shape |
|---|---|---|---|
| glafic (image-plane) | χ² = 1e30 if `chi2_checknimg=1` (default) | χ² = 1e30 always | Flat floor. [opt_point.c](https://github.com/oguri/glafic2/blob/main/opt_point.c), [glafic.h](https://github.com/oguri/glafic2/blob/main/glafic.h) |
| lenstronomy | -1e5 if `force_no_add_image` or `restrict_image_number` (both off by default) | **Nothing**: `image_position_likelihood` compares only the first min(N_obs, N_pred) images, in list order | Flat step. [position_likelihood.py](https://github.com/sibirrer/lenstronomy/blob/main/lenstronomy/Sampling/Likelihoods/position_likelihood.py) |
| Glee, SN Refsdal model | Allowed | χ² = ∞ if N_pred < N_obs | Hard cut. [Schuldt et al. 2026](https://arxiv.org/abs/2602.12329) |
| BayesLens (cluster) | Not stated | -100 in lnL **per missing image** | Graded by count. [Bergamini et al. 2021](https://arxiv.org/abs/2008.11728) |
| Lenstool | Extra detectable images of a *singly imaged* source: χ² = Σ (x_obs - x_j)²/σ² over images brighter than 3× sky noise | Model rejected when the image-transport match fails | Graded for the single-image term. [Jullo et al. 2007](https://arxiv.org/abs/0706.0048) |
| Gravity.jl | Marginalising over matchings divides by the number of matchings, so extra images lower lnL "naturally" | Unmatched observed images pay their distance | Smooth. [Lombardi 2024](https://arxiv.org/abs/2406.15280) |

- In BayesLens the -100 term fixed a real failure: without it the best fit did not produce some observed images; with it, all were reproduced and the rms went from 0.40" to 0.35" — [Bergamini et al. 2021](https://arxiv.org/abs/2008.11728).

**Local code (read, not web-cited)**
- PyAutoFit maps exceptions, NaN and inf to each search's `invalid_value`: -inf for Nautilus/dynesty/emcee/zeus/NUTS, +inf for minimisers, -1e99 for blackjax SMC. The docstring says "resample", but for a nested sampler this is a zero-likelihood point, not a redraw from a changed prior.
- `PositionsLH` is already a ramp: penalty = 1e8 × (max separation - threshold), zero inside the threshold.
- `FitPositionsImagePairRepeat` charges each unmatched image brighter than |μ| = 0.1 its squared distance to the nearest observed image over σ². Too few images are charged only through the nearest-neighbour distance; since pairing may repeat, two observed images close together can share one predicted image at little cost. If no image is returned at all there is a flat floor (residual 1e4").

### Test: cost of each penalty shape
4-D unit cube, uniform prior, narrow Gaussian peak (0.02 per axis) inside a valid box of prior fraction f; everything outside is penalised. 300 live points, 3-6 seeds, true ln Z known analytically (≈ 0). Nautilus 1.0.6, dynesty 3.2.0.

| Penalty outside the box | f | Nautilus: Δln Z (calls) | dynesty: Δln Z ± scatter (calls) |
|---|---|---|---|
| -inf | 0.01 | -0.04 (11,500) | -0.12 ± 0.10 (7,700*) |
| flat -1e8 | 0.01 | -0.04 (11,500) | +0.01 ± **0.34** (37,900) |
| ramp -1e8(1+d) | 0.01 | -0.02 (7,800) | -0.09 ± 0.02 (19,300) |
| χ² kept, minus 1e5 | 0.01 | -0.03 (7,800) | -0.00 ± 0.05 (19,000) |
| -inf | 0.0005 | -0.03 (**106,500**) | +0.04 ± 0.06 (7,700*) |
| flat -1e8 | 0.0005 | -0.04 (**106,700**) | **2 of 3 runs stopped on the plateau** (ln Z = -1e8); the third was off by +1.9 |
| ramp -1e8(1+d) | 0.0005 | -0.03 (**7,900**) | -0.07 ± 0.02 (21,300) |

*As reported by `results.ncall`; it looks as if the initial prior draws spent finding finite points may not be included, so do not read this as cheap.

- Reading: with a ramp Nautilus cost was the same at f = 0.01 and f = 0.0005; with a floor or -inf it grew about 13-fold. Evidence was correct for every shape in Nautilus.

### Inferences
- The size of the penalty does not matter to a nested sampler, only the ordering it creates (nested sampling uses likelihood ranks). So 1e5, 1e8 and 1e30 behave the same if flat, and any monotonic ramp works. The magnitude does matter to MCMC, HMC and gradient methods.
- Simplest good form: keep the ordinary χ² and *subtract* a count term, rather than *replacing* lnL with a constant. The fourth penalty row shows this is as good as an explicit ramp. glafic's replacement form is the one to avoid in nested sampling.
- The penalty can be ranked by count first and distance second: lnL = lnL_match - A·|ΔN| - (distance term). With A larger than any distance term, models with one wrong image always outrank models with two.
- Ensemble MCMC (emcee, zeus): a step of Δ in lnL is crossed with probability about e^-Δ, so a step of 100 or more is a wall. Walkers started on a flat floor random-walk with no guidance. Start walkers from a completed search in the right-count region; do not use MCMC to find that region.
- HMC/NUTS: a count term is piecewise constant, so it contributes zero gradient and appears only as rejections or divergences at caustic crossings. It is safe only if chains start and stay in one count region. If mass near a caustic matters, use nested sampling, tempering or a smooth surrogate.
- Gradient optimisers: a constant term never moves the model. Only distance-type terms steer. For extra images, "distance to nearest observed image" pulls the spurious image *towards* an observed one, i.e. to a merging pair at a fold, which is not the only way to remove it. A term that pushes the source out of the caustic (or lowers |μ| of the extra image below the detection limit) is more physical.
- Marginalising over matchings is too weak as a count penalty. With repetition allowed it costs N_obs ln(N_pred): for four observed images, going from 4 to 5 predicted costs 4 ln(5/4) = 0.9 in lnL. Treat it as a matching method, not as the count constraint. (This applies to `FitPositionsImagePairAll`.)
- Evidence: a hard cut and a very steep ramp give the same ln Z (the penalised region contributes nothing), and that ln Z includes ln of the prior fraction that has the right count. This is an Occam factor: a model that rarely makes four images is penalised for it. That is defensible (p(D, U | M)), but (i) the same rule, threshold and detection limit must be used for all models compared, and (ii) a *moderate* penalty (a few units of lnL) leaks unmeasured quantities into ln Z and should have a stated meaning, e.g. -ln(probability of missing the image).
- Changing a position threshold between two models being compared changes ln Z. Fix it across the comparison, or loosen it until it no longer cuts the posterior.

### Gaps
- I found no published test of count penalties on real lens problems across samplers. The table above is a toy.
- UltraNest and emcee were read, not run.

## Q2. Source-plane likelihoods, which cannot see extra images

### Takeaway
Published practice is source-plane search, then image-plane refinement or check. Source-plane fits mostly protect against *missing* images, except near caustics, but not at all against *extra* ones. The cheapest reliable count is a triangle mapping of a coarse image grid; parity and winding-number rules check a solver but cannot supply the count.

### Cited Findings
**What goes wrong**
- Source-plane fitting "may lead to a model producing additional images that are not actually observed", and an unweighted source-plane χ² can look good while the image-plane fit is terrible — [Kochanek, Saas-Fee lectures](https://arxiv.org/abs/astro-ph/0407232).
- glafic's manual says the image-number check "does not work for the source-plane χ²", which it calls faster but "less robust and accurate" — [glafic2 manual](https://github.com/oguri/glafic2/tree/main/manual).
- With the full magnification tensor, source- and image-plane χ² agree to a few per cent near a good fit; using only the scalar magnification is worse — [Oguri 2010](https://arxiv.org/abs/1005.3103).
- That agreement says nothing about count. On 10,400 mock cluster families, half of those where the source-plane shortcut fails badly involve a change in the number of predicted images, "which no local measure can anticipate" — [Lombardi 2026](https://arxiv.org/abs/2612.02902).
- A cheap screening statistic ε_SP (second-order error of the linearised map) with a cut of 0.15 flags 13% of families and catches 96% of harmful ones; only those need an image-plane solve. In one mock, using the shortcut for all families was "catastrophic" — [Lombardi 2026](https://arxiv.org/abs/2612.02902).

**What published analyses do**
- Lenstool: size up the region in the source plane, refine in the image plane. Posteriors were similar and the run about 8 times faster — [Jullo et al. 2007](https://arxiv.org/abs/0706.0048).
- Gravity.jl describes image-plane work as usually done only after a source-plane optimisation — [Lombardi 2024](https://arxiv.org/abs/2406.15280).
- lenstronomy: source-plane scatter term plus an optional full solve that adds a flat -1e5 — [position_likelihood.py](https://github.com/sibirrer/lenstronomy/blob/main/lenstronomy/Sampling/Likelihoods/position_likelihood.py).
- GRALE: a separate "null space" fitness. For point images it back-projects a uniform triangle grid (typically 48×48 to 64×64 squares, two triangles each) and counts triangles overlapping the estimated source as "a rough estimate of the number of images". For extended images it cuts out regions where images are seen *or could hide*, e.g. behind bright galaxies — [Liesenborgs et al. 2020](https://arxiv.org/abs/2003.10377).
- The null-space term discourages extras but does not remove them: extraneous images still appear — [Ghosh et al. 2020](https://arxiv.org/abs/2004.01724), [Perera et al. 2023](https://arxiv.org/abs/2310.19884). In one case they came from critical curves splitting an observed image into three close ones, and depended on poorly measured input positions — [Perera et al. 2023](https://arxiv.org/abs/2310.19884).
- Delayed-acceptance MCMC screens proposals with a cheap likelihood and corrects with the expensive one, still targeting the exact posterior (Christen & Fox 2005, described in [Wiqvist et al. 2018](https://arxiv.org/abs/1806.05982)).
- Re-weighting fails when the new information is sharp: importance weights fluctuating by factors of about e^5 were numerically unstable, so a rejection cut was used instead — [Gilman et al. 2024](https://arxiv.org/abs/2403.03253). Direct re-weighting with time delays caused "severe weight concentration" — [2611.35893](https://arxiv.org/abs/2611.35893). Re-weighting cluster posteriors to an exact magnification-weighted selection prior kept 3-6% of samples — [Lombardi 2026](https://arxiv.org/abs/2612.02902).

**Image-counting theory**
- Non-singular lens: n_I - n_II + n_III = 1 (minima, saddles, maxima), so the total is odd — [Fukuyama & Okamura 1997](https://arxiv.org/abs/astro-ph/9702061).
- With g infinite singularities of the potential: N = 2N₊ + g - 1, so point masses flip the parity of the count — [Petters & Werner 2010](https://arxiv.org/abs/0912.0490).
- Singular isothermal lenses have a pseudo-caustic (the "cut"), across which one image appears or disappears with no divergent magnification — [Kochanek, Saas-Fee lectures](https://arxiv.org/abs/astro-ph/0407232).
- Brute-force counting maps every image-plane triangle to the source plane and tests for the source. Lenstool avoids it for speed with an image-transport search started at each observed image, which can fail near critical lines — [Lenstool-HPC, Schäfer et al. 2020](https://arxiv.org/abs/2004.06352).
- A production-scale count (0.25" grid, triangles rasterised onto a source grid, all families of RXJ2248) took about 0.6 s per parameter vector on 8 threads; full selection-area evaluation cost 10-12 times the likelihood — [Lombardi 2026](https://arxiv.org/abs/2612.02902).

### Test: reliability of a coarse triangle count
Isothermal ellipsoid (q = 0.75, Einstein radius 1", shear 0.05), 6"×6" field, 300 random sources within ±0.6". "Truth" is a 3000×3000 grid. NumPy, one CPU core.

| Grid (cell size) | SIE + shear: correct count | Core 0.05": correct count | Time per source |
|---|---|---|---|
| 24×24 (0.25") | 66% | 81% | 0.1 ms |
| 48×48 (0.125") | 83% | 93% | 0.2 ms |
| 64×64 (0.094") | 89% | 97% | 0.2 ms |
| 100×100 (0.06") | 94% | 98% | 0.4 ms |
| 200×200 (0.03") | 97% | 99% | 1.3 ms |
| 400×400 (0.015") | 99% | 99.7% | 7 ms |

- Deflections on the grid cost only 0.1-5 ms here, for one simple profile; for a cluster they dominate.
- The winding number of β(θ) - β_s around a 3" circle was 1 for all 300 sources, whether the true count was 1, 3 or 5.
- The triangle method always reported one false image at the centre of the singular lens; excluding triangles within 0.01" of the centre removed it.

### Inferences
- *Winding number / degree cannot count images.* It gives N₊ - N₋, which is fixed by the lens (1 if non-singular), not by the source. Its use is as a check: if a solver's parities do not sum to the known value, an image was missed. It cannot detect a missed *pair*.
- Coarse-grid errors come in pairs for the same reason: a missed fold pair changes the count by 2. All failures are for sources near a caustic, where the extra pair is close together and highly magnified, so those cases need refinement.
- Being inside the caustics is equivalent to having extra images, but testing it needs the critical curves traced first, so it costs at least as much as the triangle map and needs special handling of pseudo-caustics. The triangle map is preferable.
- A critical curve must lie between two images of opposite parity. Checking det A signs at the *observed* positions costs nothing extra (the source-plane χ² already has the Jacobians) and catches wrong configurations, but says nothing about images elsewhere.
- If every observed position maps exactly to one source point, every observed position is an exact image. So a tight source-plane χ² already excludes missing images, apart from sources within the errors of a caustic. The count check is needed mainly for *extras*.
- One coarse back-traced grid can serve all sources behind one lens plane, since deflections scale with the distance ratio. PyAutoLens already shares deflections this way across families (`point/model/family.py`), so a shared count grid looks feasible. Counting is then a small per-source addition.
- A count from a coarse grid is discontinuous and slightly wrong near caustics. Use it as a graded penalty, or as a post-search check, not as a hard rejection.
- Order of preference: (1) source-plane search, then image-plane final run started from it; (2) source-plane likelihood plus shared coarse-grid extra-image term; (3) source-plane run, then count check on posterior samples. For (3), if the check passes for nearly all samples, discarding the failures is exact importance sampling with 0/1 weights. If it fails for most, or for the best fit, re-run; do not re-weight.

**A related issue: hidden source-position prior (cited)**
- Marginalising the source position with a broad lens-independent prior adds a factor |B|^(-1/2) per source that penalises magnification and breaks the mass-sheet degeneracy. Its bias grows as (σ/θ_E)√K with K sources: about 0.5 posterior half-widths on average in cluster mocks. The proposed "contrast likelihood" removes it, and a fitted (profile) source has the same lens dependence at fixed errors — [Lombardi 2026](https://arxiv.org/abs/2612.02902). This corrects the recommendation in [Lombardi 2024](https://arxiv.org/abs/2406.15280).
- Relevance here (local code): the docstrings say `FitPositionsSourceSolved` uses the marginalised form, Eq. 58 of the 2024 paper. I found no contrast-likelihood option in `autolens/point`. Worth a separate check.
- For image-plane sampling with a free source, the same paper says to *reject* (-inf) when an observed image has no counterpart, rather than penalise it — [Lombardi 2026](https://arxiv.org/abs/2612.02902). This conflicts with the sampler advice in Q1. My reading: it is right for the final posterior (both give zero weight), while a ramp is better during the search.

### Gaps
- No published lens analysis using delayed acceptance for the image count was found.
- The Test covers one simple lens. Clusters with many small critical curves will need finer or adaptive grids.

## Q3. Extended sources (parametric and pixelized)

### Takeaway
Fitting all pixels does penalise extra and missing images automatically, but only inside the mask, only above the noise, and only if the source model cannot adapt to hide the error. Pixelized sources can hide it: the classic failures are the demagnified solutions with too little or too much mass, which in effect have the wrong number of images. A position threshold is the standard guard.

### Cited Findings
**Demagnified solutions**
- Too small an Einstein radius gives an "under-magnified" source that looks like the observed image; too large gives an over-magnified, parity-inverted one. Both "can provide excellent fits to the data" — [Maresca, Dye & Li 2021](https://arxiv.org/abs/2012.04665).
- They dominate blind fits: of 100 simulated lenses modelled with PyAutoLens and no prior information, a classifier labelled 88 under-magnified, 11 over-magnified and 1 correct. Re-initialising the Einstein-radius prior from the classifier's output raised the correct number to 70 — [Maresca et al. 2021](https://arxiv.org/abs/2012.04665).
- Regularisation puts their evidence "well below" the true maximum, but they fill a large prior volume where the sampler gets stuck — [Nightingale & Dye 2015](https://arxiv.org/abs/1412.7436), [Nightingale et al. 2018](https://arxiv.org/abs/1708.07377).
- They do not exist for a parametric source, so a parametric fit is run first to initialise the mass — [Nightingale et al. 2018](https://arxiv.org/abs/1708.07377).
- Parametric sources have their own version: without a threshold "the mass model could choose to be close to zero by fitting a source to only one multiple image with its centre aligned directly behind that image" — [Etherington et al. 2022](https://arxiv.org/abs/2202.09201).

**Position thresholds**
- The idea is credited to Brewer & Lewis 2008, who used 1e-5" for a quasar. For extended sources the threshold is much looser because it is meant only to speed the search, not to constrain the lens — [Nightingale et al. 2018, App. A3](https://arxiv.org/abs/1708.07377).

| Analysis | Threshold | Source |
|---|---|---|
| AutoLens 2018 | min(3 × separation in the last fit, 0.3") | [Nightingale et al. 2018](https://arxiv.org/abs/1708.07377) |
| SLaM pipelines | Start 0.7"; then max(3 × last separation, 0.2") | [Etherington et al. 2022](https://arxiv.org/abs/2202.09201) |
| lenstronomy | User tolerance in the source plane, flat -1e3 per image beyond it | [position_likelihood.py](https://github.com/sibirrer/lenstronomy/blob/main/lenstronomy/Sampling/Likelihoods/position_likelihood.py) |
| TDCOSMO J1537 | Gaussian, 0.5 mas in the source plane | [TDCOSMO XXVIII 2026](https://arxiv.org/abs/2609.00179) |

- PyAutoLens workspace scripts use factor 3.0 and minimum 0.2" (local code), matching the published recipe.

**Masks, noise maps and demagnified central pixels**
- Fits only see pixels inside the mask. Tight masks "can, in principle, result in additional extraneous images being masked out and thus incorrect solutions being deemed acceptable", which can be checked "by computing final unmasked lens model images" — [Nightingale & Dye 2015](https://arxiv.org/abs/1412.7436).
- Demagnified central pixels can trace outside the source region and form their own source pixels, an "unphysical means" of fitting noise or lens-light residuals that biases the density slope. Fix: relocate them to the mask border — [Nightingale et al. 2018](https://arxiv.org/abs/1708.07377).
- Adaptive noise scaling lowers the χ² of badly fitted pixels by raising their variance — [Nightingale et al. 2018](https://arxiv.org/abs/1708.07377).

### Inferences
- *Extra image, parametric source*: predicted flux where none is seen costs Σ(model/noise)². It is penalised automatically if its flux would be detected and it lies inside the mask. A demagnified or lens-hidden image costs little, which is correct physically.
- *Extra image, pixelized source*: the source pixels responsible also feed the real images, so the fit cannot simply switch them off; the misfit is shared between images. The automatic penalty is real but can be softened by adding noise or structure to the source.
- *Too few images*: for a parametric source the unexplained image stays as a strong residual. A pixelized source instead reproduces it as a separate patch of source light. So "too few" shows up as a source with several disconnected clumps, or a source that looks like the image, not as a residual.
- The noise map does not give a separate count penalty; it sets the detection limit. If noise is scaled up in a region, an extra image there is hidden. Do not enable noise scaling until the count check has passed, and be wary if scaled noise appears at a predicted image with no observed counterpart.
- A position threshold does not limit extras. It says the observed positions share a source; it is silent on where else that source is imaged. It excludes the under- and over-magnified solutions because those scatter the positions.
- Cheap post-fit checks, in order: (1) render the best-fit source through the lens on an unmasked grid and list images above the noise outside the mask; (2) solve for the images of the brightest source pixel and compare with the positions used; (3) compare total magnification with a parametric fit; (4) look for disconnected source clumps.
- Loosen thresholds rather than tighten them: 3 × the last separation, floor 0.2" for galaxy-scale work, and well below the size of the source-plane separation in the demagnified solution (about the image separation itself). The threshold should not touch the final posterior: confirm that no final samples sit near it.

### Gaps
- I found no paper that measures how often pixelized fits hide a real extra image, nor a calibrated threshold as a function of Einstein radius or resolution.
- Brewer & Lewis 2008 was not read directly; it is quoted through Nightingale et al. 2018.

## Q4. Joint fits: positions, extended imaging, fluxes and time delays

### Takeaway
The count is one fact and should be charged once per source. Published joint fits use it as a gate (wrong count means rejected) while the pixels carry the weight. Positions measured from the same pixels are not independent data.

### Cited Findings
- The SN Refsdal host model adds 77,000 pixels to 106 image positions. In two of its four models the position χ² is "negligible ... as long as the image multiplicity is correct", but too few images gives χ² = ∞ and rejection "regardless of the extended-image reconstruction". The infinite term applies only when N_pred < N_obs — [Schuldt et al. 2026](https://arxiv.org/abs/2602.12329).
- They also ran two versions *without* the host's image positions, noting these "were measured from the HST images, similarly to the flux values used in the extended-image model" — [Schuldt et al. 2026](https://arxiv.org/abs/2602.12329).
- Weighting mattered: position rms was 0.39" for points only, 0.44" with equal weights and 0.70-0.73" when pixels dominated. The authors say the right weighting depends on the science goal — [Schuldt et al. 2026](https://arxiv.org/abs/2602.12329).
- TDCOSMO J1537 uses three terms: imaging, time delays, and a 0.5 mas source-plane position term whose stated purpose is to make the quasar images satisfy the lens equation. Quasar image amplitudes are free, to allow for microlensing — [TDCOSMO XXVIII 2026](https://arxiv.org/abs/2609.00179).
- lenstronomy adds imaging, time-delay, flux-ratio and position terms as a plain sum; the count check lives only in the position term — [likelihood.py](https://github.com/sibirrer/lenstronomy/blob/main/lenstronomy/Sampling/likelihood.py).
- glafic does one lens-equation solve and one matching, then uses it for positions, fluxes and delays. A wrong count returns the penalty *once* and sets the flux and delay terms to zero; parity mismatch is a separate penalty — [opt_point.c](https://github.com/oguri/glafic2/blob/main/opt_point.c).

### Inferences
- *When it double-counts.* If a bright point source is modelled in the image, an extra image already costs pixel χ². A second count penalty of finite size then charges the same evidence twice. A gate (zero when the count is right, prohibitive when wrong) does not bias the posterior among right-count models, because it is constant there. So use a gate or steep ramp, not a tuned moderate penalty.
- *When it does not.* If the point source is masked, subtracted, or outside the mask, or is seen only at another wavelength, the pixels do not carry the count and the point-source term is the only place it can enter.
- *Positions measured from the same image*: use them only through a loose threshold or gate, or drop them from the likelihood. Including them at full precision counts the pixels twice.
- *Share* across terms: one lens-equation solve, one source position (or an explicit offset between point source and host centre), one matching of predicted to observed images, one detection limit, one count decision.
- *Fluxes and delays* must not re-charge a missing image. Evaluate them on matched pairs only. An undefined flux or delay for a missing image should be left to the count term, not turned into its own large residual.
- *Fluxes tell you whether an extra image matters.* The test for an extra image should be predicted flux against the detection limit at that position, not a fixed |μ| cut. With fluxes in the fit the information is already there. Allow for microlensing and dust, e.g. a margin of about 1 mag.
- In PyAutoFit a joint fit is a factor graph summing the lnL of each analysis (`PositionsLH` is applied once in the joint imaging class). Put the count term on the point-source factor only.

### Gaps
- No paper was found that analyses the double counting of image number between point and pixel terms directly; the above is reasoning plus the Refsdal and glafic designs.

## Q5. Cluster scale: many sources, model-dominated errors

### Takeaway
Position errors are set by the model, not the measurement, so one failed source must not be allowed to veto or dominate. Charge a bounded, per-image penalty, inflate errors to match the model's real scatter, and report count failures per source.

### Cited Findings
- σ is a choice: with 0.05", 0.10", 0.30" and 0.60" the best fit and rms were similar but posterior widths differed substantially — [Abedi & Sharon 2026](https://arxiv.org/abs/2611.38464). It may include deflections by structure missing from the model.
- Common practice is to rescale errors so reduced χ² ≈ 1, or to temper the likelihood by the same factor when the model is known to be wrong — [Carousel Lens, 2602.16077](https://arxiv.org/abs/2602.16077).
- RXJ2248 used 0.48" for 56 images in 21 families — [Lombardi 2026](https://arxiv.org/abs/2612.02902).
- Requiring all predicted images to be observable contradicts real data: in RXJ2248, 5 of 21 families have a model image within 0.7" of a cluster member — [Lombardi 2026](https://arxiv.org/abs/2612.02902).
- BayesLens uses a bounded -100 per missing image — [Bergamini et al. 2021](https://arxiv.org/abs/2008.11728); the Refsdal model uses ∞ per family — [Schuldt et al. 2026](https://arxiv.org/abs/2602.12329).
- Fitted noise needs care: with a free common error and fitted source positions, σ² is biased low, by a factor 2 for doubles; the contrast likelihood corrects this — [Lombardi 2026](https://arxiv.org/abs/2612.02902).
- Families can be treated by different schemes in one fit (some source-plane, some image-plane) if constants are kept and each family uses the same scheme in all models compared — [Lombardi 2026](https://arxiv.org/abs/2612.02902).
- General outlier treatment: a mixture model with a bad-data component, marginalised analytically, is preferable to sigma clipping or removing points by hand — [Hogg, Bovy & Lang 2010](https://arxiv.org/abs/1008.4686).

### Inferences
- *Why one source dominates.* With σ = 0.05" and an extra image 5" away, the distance-squared charge is (5/0.05)² = 1e4 in χ², equal to thousands of well-fitted images. A cap per image (or a robust form such as a Student-t or a mixture) keeps the ranking without the veto.
- *Suggested per-image form.* For an unmatched observed image: ln[(1-p)·N(d; σ) + p·U], with p a small outlier probability (0.01-0.05) and U = 1/(area searched). This is bounded below by ln(pU), about -13 for p = 0.01 and a 1 arcmin² field (-4.6 - 8.2, working in arcsec). For an unmatched predicted image: ln(probability it was missed), from its predicted flux and position. Both have units of lnL and a meaning, so evidences stay interpretable.
- *But a bounded penalty can be bought off.* With 100 sources the fit may prefer to abandon a hard family. Use the bounded form for the final inference, count abandoned images per family, and flag any family abandoned in more than, say, half of the posterior.
- *During the search* use an unbounded but slowly growing form (e.g. linear or logarithmic in distance) so far-away models still slope inward. A sum over sources is a natural ramp: models with 3 failed families rank above those with 10. This is another reason not to return one floor when any family fails.
- *With tens of sources, "all counts right" as a hard gate is too strict*: if each family passes independently 95% of the time at the truth because of unmodelled substructure, 40 families all pass only 13% of the time.
- *Per-source diagnostics*: report per family ΔN, lnL contribution, and leave-one-family-out change. True per-source evidences need a refit with and without the family.
- Exclude predicted images near bright members and outside the field from the extra-image term, as GRALE does with its cut-out regions.

### Gaps
- I found no published cluster strong-lens analysis with a mixture or heavy-tailed likelihood on image positions, nor per-source evidence. Absence from a limited search is not proof.
- The values of p, U and flagging levels are suggestions, untested.

## Q6. Recommendations for each fit type and search

### Takeaway
One rule covers most cases: rank by a slope during the search, gate by a check at the end, and charge the count once per source with a detection limit.

### Cited Findings
- Based on the sources in Q1-Q5; the table itself is inference except where those sections cite support.

### Inferences

| Fit type | Nested sampling (Nautilus, dynesty, UltraNest) | Ensemble MCMC | Gradient optimiser / HMC |
|---|---|---|---|
| **Image-plane point source** | Keep χ² and subtract a count term; never replace lnL with a floor. Too few: nearest-image distance. Too many: detectable images only | Start from a finished search inside the right-count region; hard rejection is then fine | Multi-start with distance-type terms; count term carries no gradient. HMC only within one count region; temper if near a caustic |
| **Source-plane point source** | Search freely, then image-plane final run. Or add a shared coarse-grid extra-image term (≥ 100×100 for a galaxy, central cell excluded) | Same start; check the count on posterior samples | Best-behaved case: smooth. Check count after; do not differentiate through the count |
| **Parametric extended source** | Position threshold as a ramp (as now); 0.7" first fit, then max(3×sep, 0.2"). Unmasked render check | Start from nested or optimiser result | Works from multi-start; use a smooth hinge on the threshold rather than a switch |
| **Pixelized source** | Always chain from a parametric fit with a threshold. Check source for clumps and unmasked image for extras. Same threshold in every model compared | Not for finding the solution | Only from a good start; the demagnified solutions are true local maxima |
| **Joint point + pixels** | One gate on the point-source factor, once per source; positions measured from the same pixels only through the threshold | Same | Same, with matched pairs fixed during a trajectory |
| **Cluster (tens of sources)** | Sum of bounded per-image terms; σ near the real model scatter (0.3-0.6"); image-plane solve only for families near caustics | Same | Source-plane likelihood for most families; robust per-image term is smooth and gradient-friendly |

General rules:
1. No constant floor anywhere a search can start. If one is needed (no image returned at all), make it depend on the source-plane scatter of the observed positions, which is always defined. This is the simplest ramp for the zero-image case.
2. Use -inf only for truly undefined models, not for wrong counts, until the final run.
3. Before comparing evidences: identical count rule, detection limit, mask and threshold in both models. State that ln Z includes the chance of making the observed number of images.
4. Ignore extras that could not have been seen: below the flux limit, under the lens or a cluster member, or outside the field. State the limit used.
5. Every fit type ends with the same check: solve for all images of the best-fit source on an unmasked grid and report ΔN per source, extras with predicted flux, and the fraction of posterior samples with the right count.
6. If fewer than about 90% of samples pass, treat it as a modelling problem and refit, not as something to re-weight (the 90% is a judgement, not a sourced number).

### Gaps
- None of this table has been tested end to end on lens data. The first experiments worth running: (a) `FitPositionsImagePairRepeat` with a per-image cap versus the current unbounded distance-squared charge; (b) source-plane fits with and without a shared coarse-grid extra-image term, on systems where the truth has an undetected image; (c) evidence comparisons with thresholds of 0.2", 0.5" and 1".
