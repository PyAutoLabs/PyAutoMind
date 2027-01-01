# How strong-lens codes and published analyses treat over- and under-prediction of point-like multiple images

Conventions. **Over-prediction** = model makes more images than observed (P > I). **Under-prediction** = fewer (P < I). I = observed, P = predicted.
"SOURCE READ" = I read the code myself at the commit given. "PAPER" = stated in a paper I read. "UNVERIFIED" = I could not confirm it.

Commits read (all fetched 2026-12-31):

| Code | Repository | Commit |
|---|---|---|
| glafic2 | oguri/glafic2 | f3030a50 (2026-10-02) |
| lenstronomy | lenstronomy/lenstronomy | 48af0f12 (2026-12-31) |
| Lenstool | tomresseguier/lenstool-perso (**a fork**, "altered version of lenstool"; the official GitLab host is blocked) | ebd34f20 (2026-04-14) |
| Lenstool-HPC | cerschae/Lenstool-HPC | af57aacf (2019-07-11) |
| Herculens / helens | Herculens/herculens, Herculens/helens | 1322147c, baac893d |
| GLASS | jpcoles/glass | 15ea624e (2018-09-06) |
| GIGA-Lens | giga-lens/gigalens | 702198e9 (2022-05-26) |

---

## 1. What rule does each code use?

### Takeaway
There is no standard. Rules fall into six families: (a) hard rejection on a wrong count (glafic default); (b) reject only if an *observed* image has no solution, and never look for extras (Lenstool image-plane); (c) a fixed log-likelihood step for extras (lenstronomy, optional, off by default); (d) a fixed cost per missing image, extras ignored (Lenstool-HPC); (e) a probabilistic normalisation that grows with the number of predicted images (Gravity.jl); (f) null-space area or triangle overlap (GRALE, early WSLAP+). Source-plane chi-squared in every code is blind to both errors.

### Summary table

| Code (mode) | Too many predicted | Too few predicted | Depends on brightness? | Default | Evidence |
|---|---|---|---|---|---|
| glafic, image plane, `chi2_checknimg=1` | chi2 = 1e30 | chi2 = 1e30 | No | **Default** | SOURCE READ |
| glafic, image plane, `chi2_checknimg=0` | Free (unmatched predictions ignored) | chi2 = 1e30 | No | Option | SOURCE READ |
| glafic, source plane, `chi2_splane=1` | Not seen | Not seen | No | Option | SOURCE READ |
| Lenstool, image plane (`forme` < 0), Bayesian (`inverse` > 2) | Not seen | Sample rejected | No | `forme = -1` is default | SOURCE READ (fork) + PAPER |
| Lenstool, image plane, `inverse` <= 2 or final report | Not seen | Residual set to **zero**; counted in `nwarn` | No | n/a | SOURCE READ (fork) |
| Lenstool, source plane (`forme` >= 0) | Not seen | Not seen | No | Option | SOURCE READ (fork) |
| Lenstool, single-image system | Sum over all predicted images of squared distance / sigma^2 | n/a | No in code; paper says yes | On if a system has 1 image | SOURCE READ + PAPER |
| Lenstool-HPC brute force | Ignored | +100 x n_images per missing pair | No | Yes | SOURCE READ |
| lenstronomy `source_position_likelihood` | Not seen | Not seen | No | On for `LENSED_POSITION` | SOURCE READ |
| lenstronomy `image_position_likelihood` | Free if extras sort last; otherwise mis-paired | **Free** (list truncated) | No | Off | SOURCE READ + run |
| lenstronomy `force_no_add_image` | logL -= 1e5, once | None | Only via global `magnification_limit` | Off | SOURCE READ |
| lenstronomy `restrict_image_number` | logL -= 1e5, once | None | Only via global `magnification_limit` | Off | SOURCE READ |
| lenstronomy flux ratio / time delay | logL = -1e15 | logL = -1e15 | No | When used | SOURCE READ |
| Gravity.jl marginalised, with repetition | -I ln P | Nearest predicted image (may be shared) | No | Choice of user | PAPER |
| Gravity.jl without repetition | -ln[P!/(P-I)!] | Undefined; needs P >= I | No | Choice of user | PAPER |
| GLEE | Not in sampler (2024); null-detection rejection (2026) | Not documented | **Yes** (flux or \|mu\| limit) | Analysis-specific | PAPER |
| GRALE | Null-space fitness, separate objective | Not a count rule (source-plane overlap) | No (regions masked by hand) | Optional | PAPER |
| WSLAP+ | Null-space penalty proposed 2005; not used in 2017 | Not a count rule | No | Off | PAPER |
| PixeLens | Suppressed indirectly by priors | n/a (linear lens equation) | No | Yes | PAPER |
| GLASS | Post-processing filter | n/a | Optional | Optional | PAPER |
| Herculens | Truncated at `nsolutions` | Padded with a spurious position | No | n/a | SOURCE READ |
| GIGA-Lens (this commit) | No image-position likelihood found | same | n/a | n/a | SOURCE READ (search) |

### Cited Findings

#### glafic (Oguri 2010, 2021)
- Rule in `chi2calc_point_iplane()`, lines 221-225: `if(((ni != obs_numimg[i]) && (chi2_checknimg == 1)) || (ni < obs_numimg[i])){ c2[0] = c2[1] = chi2pen_nimg; ... return chi2pen_nimg; }`. So under-prediction is always fatal; over-prediction is fatal only with `chi2_checknimg = 1`. — [opt_point.c](https://raw.githubusercontent.com/oguri/glafic2/main/opt_point.c)
- Defaults: `DEF_CHI2_CHECKNIMG 1`, `DEF_CHI2PEN_NIMG 1.0e30`, `DEF_CHI2PEN_PARITY 1.0e30`, `DEF_CHI2PEN_RANGE 1.0e30`, `DEF_CHI2_POINT_SPLANE 0`, `DEF_CHI2_USEMAG 0`, `DEF_CHI2_RESTART 0`, `DEF_CHI2_RESTART_MAX 1000`. The three penalties are user-settable (`chi2pen_nimg`, `chi2pen_parity`, `chi2pen_range`). — [glafic.h lines 124-140](https://raw.githubusercontent.com/oguri/glafic2/main/glafic.h), [init.c lines 188-196](https://raw.githubusercontent.com/oguri/glafic2/main/init.c)
- Matching is greedy and one-to-one: observed images in list order each take the nearest unused prediction, optionally restricted to the observed parity. If no unused prediction with the right parity is left, the whole system returns `chi2pen_nimg` (lines 231-247). — [opt_point.c](https://raw.githubusercontent.com/oguri/glafic2/main/opt_point.c)
- A central image is counted like any other. The count uses every image `findimg()` returns; I found no brightness or magnification cut between `findimg()` and the count test. — [opt_point.c lines 219-225](https://raw.githubusercontent.com/oguri/glafic2/main/opt_point.c)
- Source-plane mode never solves the lens equation, so it cannot see the count. The `chi2pen_nimg` value is reused only when a single image's quadratic form goes negative (line 498). — [opt_point.c](https://raw.githubusercontent.com/oguri/glafic2/main/opt_point.c)
- Manual wording: `chi2_checknimg`, if 1, "checks the number of images, and discard any models that predict different number of images from the observation. If =0 no check is made"; source-plane mode is "much faster to compute but less robust and accurate". — [man_glafic.pdf](https://github.com/oguri/glafic2/blob/main/manual/man_glafic.pdf). The manual's "no check" is not the full story: the code still rejects P < I when the flag is 0.
- `chi2_restart` is only the number of repeated simplex optimisations (negative = repeat until converged). `chi2_usemag` only selects fluxes / magnitudes / absolute magnification. **Neither is an image-count rule.** — [man_glafic.pdf](https://github.com/oguri/glafic2/blob/main/manual/man_glafic.pdf)
- The shipped sample inputs differ: `point.input` uses `chi2_splane 0`, `chi2_checknimg 1`; `multilens_point.input` uses `chi2_checknimg 0`. — [samples](https://github.com/oguri/glafic2/tree/main/samples)
- Oguri's own SDSS J1004+4112 cluster model used source-plane chi-squared; he found it agrees with the image-plane value "within a few percent level" near the best fit, but the approximation assumes predicted and observed positions are already close. — [Oguri 2010, arXiv:1005.3103, App. 2](https://arxiv.org/abs/1005.3103)

#### Lenstool (Jullo et al. 2007)
Code below is from a public fork; comments in it credit upstream developers (BCLEMENT, EJ), but I could not diff it against the official repository.
- `forme` selects the mode: `I.forme >= 0` calls `chi2_src` (source plane), otherwise `chi2_img` (image plane). — [o_chi.c lines 385-392](https://raw.githubusercontent.com/tomresseguier/lenstool-perso/main/src/o_chi.c). Default is `I.forme = -1`, i.e. image plane. — [set_default.c line 61](https://raw.githubusercontent.com/tomresseguier/lenstool-perso/main/src/set_default.c)
- Image-plane variants seen in the code: -1 per-image sigma; -2 same with a magnification-weighted barycentre; -3 fixed source; -10 and -11 sigma from image shape. — [o_chi.c lines 1547-1685](https://raw.githubusercontent.com/tomresseguier/lenstool-perso/main/src/o_chi.c)
- **It does not solve for all images.** For each observed image it searches locally, starting from a triangle centred on that image (`unlens_bc_single`), or by Newton from the observed position (`newton 1`, off by default). So each prediction is tied to one observation, and extra images are never looked for. — [unlens_bc.c lines 138-254](https://raw.githubusercontent.com/tomresseguier/lenstool-perso/main/src/unlens_bc.c)
- "By definition, the observed image is coupled to the predicted image all along the iterative refinement"; but for models with a different configuration "the method fails and that particular model is then rejected. This usually happens when the model is not yet well determined, and it can slow the convergence of the model significantly." — [Jullo et al. 2007, arXiv:0706.0048, sec. 3.2](https://arxiv.org/abs/0706.0048)
- Failure criterion: the final triangle must reach the source barycentre to within 0.1 arcsec after dividing by the amplification-like factor `amp` (`D < 0.1`). On failure the function returns 0 **and sets the predicted position equal to the observed position**. — [unlens_bc.c lines 201-217](https://raw.githubusercontent.com/tomresseguier/lenstool-perso/main/src/unlens_bc.c)
- What failure costs: with `M.inverse > 2` (Bayesian sampling) `chi2_img` returns -1, and the sampler callback returns 0, which BayeSys defines as "0 = DO NOT USE" (hard rejection). — [o_chi.c lines 1615-1624, 1783-1784](https://raw.githubusercontent.com/tomresseguier/lenstool-perso/main/src/o_chi.c); [bayesapp.c lines 311, 391-395, 549-550](https://raw.githubusercontent.com/tomresseguier/lenstool-perso/main/src/bayesapp.c)
- With `M.inverse <= 2`, or in the results report (`CHIRES` build), the failed image is kept with zero residual. The report counts failures in the `nwarn` column and divides the rms by the number of images *found*, not observed. — [o_chi.c lines 1700-1778](https://raw.githubusercontent.com/tomresseguier/lenstool-perso/main/src/o_chi.c)
- "Chi2 proximity bug fix": if two observed images of one family converge to the same prediction (within 1e-3 arcsec in x and y), chi2 gains (30 arcsec)^2 / sigma^2. The variable is `chip_penalty_dist = 30`. — [o_chi.c lines 1657-1736](https://raw.githubusercontent.com/tomresseguier/lenstool-perso/main/src/o_chi.c)
- **Singly-imaged source penalty** (over-prediction, by design): chi2_single = sum over the n_k predicted images of [x_single - x_j]^2 / sigma_single^2. The paper counts only images "above the detection limit (defined to be 3 times the sky noise flux in the object detection aperture)", calls it "a smooth way of converging", and says it gives only an upper limit on enclosed mass. — [Jullo et al. 2007, eq. 6, sec. 2.3.2](https://arxiv.org/abs/0706.0048)
- In the code this is `chi2SglImage`, applied whenever a system has one image and `nimages > 1`. It sums over all solutions; I saw **no flux or detection-limit test**. — [o_chi.c lines 907-989](https://raw.githubusercontent.com/tomresseguier/lenstool-perso/main/src/o_chi.c)
- Source-plane mode compares each traced position with the barycentre; no lens equation is solved, "so calculation of the chi2 is very fast". Jullo et al. recommend a source-plane first pass, then image plane: similar posteriors, about 8 times faster. — [Jullo et al. 2007, eq. 10 and fig. 3](https://arxiv.org/abs/0706.0048)

#### Lenstool-HPC (Schäfer et al. 2020)
- Different algorithm: every observed image is traced to the source plane, each source is solved by brute force for all images, each prediction goes to its closest observed image, and duplicates are passed to another unmatched observed image. — [chi_CPU.cpp](https://raw.githubusercontent.com/cerschae/Lenstool-HPC/master/src/chi_CPU.cpp)
- Missing: "If we do not find a correpsonding image, we add a big value to the chi2 to disfavor the model": `*chi += 100.*nimages_strongLensing[source_id];` per missing (source i, image j) pair. Surplus predictions add nothing. In this file the position term itself is raw squared distance with no division by sigma. — [chi_CPU.cpp, end of the chi-square loop](https://raw.githubusercontent.com/cerschae/Lenstool-HPC/master/src/chi_CPU.cpp)
- The authors say the chi2 is "resistant to missing image problem near caustic lines because of the bruteforce approach used". — [arXiv:2004.06352](https://arxiv.org/abs/2004.06352)

#### gravlens / lensmodel (Keeton 2001)
- Defines the image-plane chi2 (eq. 6) and source-plane chi2 (eq. 10) as sums over images, with xobs,i paired to xmod,i; I found no rule there for a wrong number of images. Keeton recommends source plane only for initial searches: it is accurate "only if a good model is already known". — [Keeton 2001, astro-ph/0102340, sec. 4.1](https://arxiv.org/abs/astro-ph/0102340)
- Flags exist for "parity checking, source plane chi2, tiling and others". — [HydraLens paper, arXiv:1502.02202](https://arxiv.org/abs/1502.02202)
- `checkparity` semantics, any extra-image rule and any central-image magnification rule: UNVERIFIED (see Gaps).
- A published galaxy-scale use of a brightness-based extra-image term (I did not confirm which code): Chen et al. on CXOCY J2201 give each extra image a chi2 that depends on its flux. Threshold: flux ratio A/extra = 10, treated as 2.5 sigma, so chi2_extra = 6.25; images N times brighter add N x 6.25. — [Chen et al. 2013, arXiv:1211.6449](https://arxiv.org/abs/1211.6449)

#### GLEE (Suyu & Halkola 2010)
- Position likelihood is Gaussian over the observed images of each system (eq. 8). Extras are checked afterwards: the model reproduces the images "without predicting extra images that can be detected in the data"; a predicted 5th image near the satellite is accepted as undetectable. — [Suyu & Halkola 2010, arXiv:1007.4815](https://arxiv.org/abs/1007.4815)
- 2024 (HE0230-2130): "As it is difficult to incorporate into the sampling process the fact that there is not a fifth, observable image, we use the four modeled image positions as a constraint for our models and subsequently select those model realizations that predict the correct number of images." A sample counts as a candidate if it makes four images **or if all extras are below the flux limit**, via |mu_min| = |mu_i| K_min / K_i. Extras are found by Delaunay triangulation of the image plane, using the mean weighted source position. A separate, slightly higher limit applies within 0.2 arcsec of galaxy G2. — [Ertl et al. 2024, arXiv:2308.05181, sec. 4](https://arxiv.org/abs/2308.05181)
- Candidate fraction ranged from 0% to 12% over 12 model classes. The two singular power-law classes gave 0%. — [Ertl et al. 2024, table 5](https://arxiv.org/abs/2308.05181)
- 2026 (SN Winny / SN 2025wny): "We explicitly discarded any model realisation predicting additional images that were not observed, provided their predicted macro-magnification exceeded |mu| > 0.1." Injected sources showed the noise limit was about |mu| = 0.4; the factor of ~4 margin covers micro- and millilensing. Results did not change for thresholds from 0.1 to 1.5. — [Ecker et al. 2026, arXiv:2602.16620, sec. 3.4](https://arxiv.org/abs/2602.16620)

#### Gravity.jl (Lombardi 2024) — described as proprietary; paper only
- States the problem directly: the solver "might produce too many or too few predicted images", and predictions "might not be associated with the observed ones in a one-to-one way". — [arXiv:2406.15280, sec. 4](https://arxiv.org/abs/2406.15280)
- Three options (sec. 4.2):
  1. **Direct association**: needs I = P (eq. 29).
  2. **Best match** (eq. 31): with repetition, each observed image takes the closest prediction in Mahalanobis distance, so two observed images may share one. Without repetition, one-to-one, which "requires that ... P >= I. This is potentially problematic, as it might prevent a convergence if the lensing model is far from a realistic configuration."
  3. **Marginalised over matches** (eqs. 32-37): uniform prior 1/|Sigma|, with |Sigma| = P^I (with repetition) or P!/(P-I)! (without). With repetition: ln L = -I ln P + sum_i LogSumExp_p ln P(obs_i | pred_p) (eq. 34).
- "The use of the normalization 1/|Sigma| ... introduces, effectively, a factor that penalizes cases where we have many images predicted and only a few images observed ... naturally encapsulates a penalty factor for unobserved images." — [arXiv:2406.15280, end of sec. 4.2.3](https://arxiv.org/abs/2406.15280)
- **There is no separate "missing-image term" in this paper**; the normalisation is the only count-dependent piece I found.
- On source-plane fits: they "would not highlight possible issues of the lensing model, as the predictions of bright counterimages that are not observed in the data." — [arXiv:2406.15280, sec. 6.1](https://arxiv.org/abs/2406.15280)

#### lenstronomy
All from [position_likelihood.py](https://raw.githubusercontent.com/lenstronomy/lenstronomy/main/lenstronomy/Sampling/Likelihoods/position_likelihood.py) unless noted.
- Constructor defaults: `image_position_uncertainty=0.005`, `astrometric_likelihood=False`, `image_position_likelihood=False`, `source_position_likelihood=None` (becomes True if the point-source list has `LENSED_POSITION`), `source_position_tolerance=None`, `source_position_sigma=0.001`, `force_no_add_image=False`, `restrict_image_number=False`, `max_num_images=None` (lines 12-27, 64-68).
- `force_no_add_image`: solves the lens equation in a window 1.5 times wider and, if any `LENSED_POSITION` component has more images than given, `logL -= 10.0**5` (lines 129-136, 171-189). One flat step, whatever the number of extras.
- `restrict_image_number`: `if len(ra_image_list[0]) > self._max_num_images: logL -= 10.0**5` (lines 137-147). Only the **first** point-source component is tested. `max_num_images` must be given or a ValueError is raised (lines 86-89), although the docstring says it has a default.
- `image_position_likelihood`: `len_i = min(len(observed), len(predicted))`, then images are compared index by index over the first `len_i` (lines 247-256). There is no nearest-neighbour matching and no cost for a length mismatch.
- I ran `PositionLikelihood.logL` with a stub point source and four observed images (sigma 0.005): exact match gives 0.0; only 2 of 4 predicted gives **0.0**; no images predicted gives **0.0**; two extras listed last gives **0.0**; one extra listed first gives **-219602** because every pair is shifted. — own test of the [source file above](https://raw.githubusercontent.com/lenstronomy/lenstronomy/main/lenstronomy/Sampling/Likelihoods/position_likelihood.py)
- Solver output is sorted by arrival time by default (`arrival_time_sort=True`), so an extra image shifts the index of all later ones. The solver can drop faint images through `magnification_limit` (default None). — [lens_equation_solver.py](https://raw.githubusercontent.com/lenstronomy/lenstronomy/main/lenstronomy/LensModel/Solver/lens_equation_solver.py)
- `source_position_likelihood`: maps sigma through the local Jacobian; if `source_position_tolerance` is set, adds `logL -= 10**3` for each image off by more than the tolerance; singular covariance returns `-(10**15)` (lines 302-326). It never solves for images.
- `check_matched_source_position` is **not in the current code** (search of Sampling, PointSource, Workflow, Solver and ImSim found nothing). The present equivalent is `source_position_tolerance`. That it is the old name is UNVERIFIED.
- Flux ratios: a length mismatch returns `-(10**15)`. — [flux_ratio_likelihood.py lines 100-101](https://raw.githubusercontent.com/lenstronomy/lenstronomy/main/lenstronomy/Sampling/Likelihoods/flux_ratio_likelihood.py). Time delays: same value on mismatch. — [time_delay_likelihood.py lines 190-191, 219-220](https://raw.githubusercontent.com/lenstronomy/lenstronomy/main/lenstronomy/Sampling/Likelihoods/time_delay_likelihood.py)

#### Herculens / helens (JAX)
- `log_prob_image_plane` traces the model's image positions, solves from the mean source position, and returns minus the sum of squared distances over sigma^2 (default `sigma_image=1e-3`), compared element by element. No matching, no count term, and no factor 1/2. — [point_source.py lines 195-218](https://raw.githubusercontent.com/Herculens/herculens/main/herculens/PointSourceModel/point_source.py)
- The solver returns a fixed-size array (`nsolutions=5`) from `jnp.where(inds, size=nsolutions)`. More solutions than that are dropped silently; fewer are padded with index 0, i.e. the first triangle. — [helens solver.py](https://raw.githubusercontent.com/Herculens/helens/main/helens/solver.py). (The padding value is JAX's documented default, not something this code sets.)
- Duplicates are handled for flux only: repeated solutions get amplitude 1e-20. — [point_source.py, `_zero_amp_duplicated_images`](https://raw.githubusercontent.com/Herculens/herculens/main/herculens/PointSourceModel/point_source.py)

#### Light-Traces-Mass (Zitrin)
- Fit measure is the sum of squared image-plane distances over the *observed* images. — [Zitrin et al. 2009, arXiv:0902.3971, eq. 14](https://arxiv.org/abs/0902.3971). CLASH version uses the same form with sigma_pos = 0.5 arcsec. — [Zitrin et al. 2015, arXiv:1411.1414](https://arxiv.org/abs/1411.1414). Neither passage states a count penalty.
- Counts are used as a diagnostic: too shallow a galaxy profile "generally predicts extra unobserved images"; too steep "generally does not reproduce all the observed images"; too much smoothing gives "extra or missing images". — [Zitrin et al. 2009, sec. 4.6.1](https://arxiv.org/abs/0902.3971)

#### GIGA-Lens
- A search of this repository for image-position or centroid terms found no point-image likelihood. — [giga-lens/gigalens](https://github.com/giga-lens/gigalens)

### Inferences
- glafic's 1e30 is flat: outside the correct-count region there is no gradient. It suits a multi-start simplex, not gradient or nested samplers.
- Lenstool sets a failed solve to zero residual. Only the separate rejection stops this being a reward, so it can flatter a reported rms.
- lenstronomy's position likelihood rewards *under*-prediction: a model with no images scores as well as a perfect one, unless another term blocks it. `force_no_add_image` and `restrict_image_number` guard only the other direction.
- Gravity.jl's penalty is mild and ignores detectability. For I = 4: P = 6 costs 4 ln(6/4) = 1.6 in ln L, P = 5 costs 0.9. A bright extra and an invisible central image cost the same. The same term slightly *favours* P < I; under-prediction is then penalised only through the distance to the nearest prediction.
- Every count test on raw solver output will flag the faint central image of a non-singular mass profile unless there is a brightness or magnification cut.

### Gaps
- Official Lenstool GitLab (git-cral.univ-lyon1.fr), the LAM project page, Keeton's gravlens manual (physics.rutgers.edu) and GRALE's current host (codeberg.org) are blocked by the network policy. Lenstool statements rest on a fork plus the 2007 paper.
- gravlens `checkparity`, any wrong-count penalty and central-image rules remain unverified.
- GLEE and Gravity.jl source code is not public, so internals are from papers only.
- No code was found for LTM.

---

## 2. What do cluster papers do about counter-images that are predicted but not seen?

### Takeaway
Mostly by hand. Teams check the predicted position, brightness and contamination, then list, exclude or iterate. I found no cluster-scale parametric paper that puts undetected predicted images into the likelihood; the exceptions are GRALE's null space and Lenstool's rarely used single-image term.

### Cited Findings
- **By depth and by eye.** Richard et al. 2021 (MUSE atlas, Lenstool) keep a system if they can explain the missing counter-image by "(a) its much lower magnification, (b) its strong contamination by a cluster member or foreground source, or (c) it being outside the MUSE FoV". If it is "predicted to be bright and isolated, but is not seen", they remove the low-confidence source from the redshift catalogue. The *data* are changed, not the likelihood. — [arXiv:2009.09784, sec. 3](https://arxiv.org/abs/2009.09784)
- **Explicit 5-sigma limit with iteration.** RX J1347.5-1145 (glafic): each predicted extra is compared in position, morphology, colour, surface brightness and redshift. Limits are about m_F814W = 28.4 mag and 24.9 mag/arcsec^2. A real candidate becomes a new constraint; for a false prediction they "vary the input model parameters" and start again. — [Köhlinger & Schmidt 2014, arXiv:1310.0021](https://arxiv.org/abs/1310.0021)
- **Listed, not used.** Lagattuta et al. 2017 (Abell 370, Lenstool): "Images in italics are predicted by the model, but no suitable counterimage is seen in HST data. We do not include these images as model constraints, but we present them here for completeness." — [arXiv:1611.01513](https://arxiv.org/abs/1611.01513)
- **Reported a posteriori.** Bergamini et al. 2021 (MACS J0416): the model gives 226 images of 66 sources, of which "44 additional images predicted a posteriori ... are still waiting for a secure identification". — [arXiv:2010.00027](https://arxiv.org/abs/2010.00027)
- **Extended-image check after the fit.** Bergamini et al. 2023 forward-model surface brightness. For system 4, two rival models "predict the formation of several additional bright images ... that are not observed in the Hubble images"; for system 16 "only our lens model can accurately reproduce the observed number of multiple images". — [arXiv:2208.14020, figs. 9 and 11](https://arxiv.org/abs/2208.14020)
- **Excluding systems.** Limousin et al. 2007 (Abell 1689) drop system 20 partly because "we expect a third image which is not seen" (colours and spectra also differ). — [astro-ph/0612165](https://arxiv.org/abs/astro-ph/0612165)
- **Explained by demagnification.** Sharon et al. 2020 (SGAS): the model predicts a central image "2-4 magnitudes fainter, in the light of the central galaxies. We do not identify this image in the current data depth." Predicted candidates are identified but not used as constraints. — [arXiv:1904.05940](https://arxiv.org/abs/1904.05940). Diego et al. 2015 call such images "very unlikely to be uncovered". — [arXiv:1410.7019](https://arxiv.org/abs/1410.7019)
- **A bright non-detection left as a tension.** RELICS SPT-CLJ0615: the predicted counter-image is only 0.04 mag fainter than the arc and "should be visible at the depth of our images; however a search in that region has not yielded a counter-image". — [arXiv:1805.09834](https://arxiv.org/abs/1805.09834). JWST data later gave a candidate counter-image that earlier works could not identify "at the shallower depth of the HST data". — [arXiv:2404.10770](https://arxiv.org/abs/2404.10770)
- **Caminha and Grillo**: MACS J0416 and RXC J2248 papers define chi2 over the observed images only (e.g. eq. 4 in [arXiv:1512.04555](https://arxiv.org/abs/1512.04555)). I found no count or null-image term in those or in [arXiv:1903.05103](https://arxiv.org/abs/1903.05103), [arXiv:1511.04093](https://arxiv.org/abs/1511.04093), [arXiv:1607.03462](https://arxiv.org/abs/1607.03462) (keyword search, not a full read).
- **Under-prediction in practice (GLEE).** Chirivì et al. 2018 (MACS J0416): the best fit makes 106 of 107 images, because two images near a critical curve merge into one. They kept the model and, for the mock, moved the observed position by hand so the image would be predicted. — [arXiv:1706.07815, sec. 4.2.2](https://arxiv.org/abs/1706.07815)
- **Falling back to source plane.** Halkola et al. 2006 (Abell 1689) used source-plane chi2 for seven systems near critical lines whose model images were "ill determined". — [astro-ph/0605470](https://arxiv.org/abs/astro-ph/0605470)
- **Comparison project** (Meneghetti et al. 2017): Diego's WSLAP+ team says "The code can also predict more multiple images than observed. This is not being factored in at the moment"; the GRALE team used a null space per source, with holes where counter-images were possible. — [arXiv:1606.04548, secs. 3.3-3.4](https://arxiv.org/abs/1606.04548)
- **Galaxy scale, JWST supernova.** For SN 2025wny, a lenstronomy analysis solves the lens equation for each of 10^4 posterior samples: 98.0% give five images, 1.3% seven, 0.7% six. The extra pair would be brighter than several observed images, yet the samples are kept "since the presence or absence of additional images is not included as an explicit likelihood constraint". — [arXiv:2608.28430, sec. 5.2](https://arxiv.org/abs/2608.28430). A different team, on the same lens, penalised models with more than five images. — [arXiv:2602.16620, sec. 3.3](https://arxiv.org/abs/2602.16620)

### Inferences
- The missing-image evidence enters cluster work through constraint selection, so it is applied unevenly and leaves no trace in chi2 or the evidence.
- Reported rms says nothing about spurious images: it is averaged over observed images only.

### Gaps
- I did not find an explicit statement on this from Mahler et al. 2018 ([arXiv:1702.06962](https://arxiv.org/abs/1702.06962)) or Richard et al. 2014 ([arXiv:1405.3303](https://arxiv.org/abs/1405.3303)) by keyword search; a full read could change that.

---

## 3. Which codes use the null space ("no image here"), and how?

### Takeaway
GRALE is the one code that uses it routinely, as a separate objective in a genetic algorithm. WSLAP+ proposed it first but was not using it in the 2017 comparison. GLASS filters after sampling. Parametric codes mostly lack it.

### Cited Findings
- **WSLAP (Diego et al. 2005)** proposed it "for the first time": minimise phi = R^2 + lambda * sum_k g(f_k), with g = 1/(e^{f_k} - mu) and f_k = |beta_k - beta_o|^2 / sigma_k^2, over empty-sky pixels k; mu rises towards 1 so that pixels are pushed out of the source. Only pixels that land near a source are kept, to save time. Effect: "small changes in the mass plane" and a solution less dependent on the stopping threshold. — [astro-ph/0408418, sec. 6, eqs. 30-32](https://arxiv.org/abs/astro-ph/0408418)
- Liesenborgs et al. 2007 say that version used only null-space points next to the images, so it limits image size but "obviously fails to avoid the extra images". — [arXiv:0707.2538, sec. 3.2](https://arxiv.org/abs/0707.2538). As of 2017 the WSLAP+ team only "plan to incorporate the null space". — [arXiv:1606.04548, sec. 3.3.3](https://arxiv.org/abs/1606.04548)
- **GRALE, extended images**: source shape = convex envelope of the back-projected images. The empty sky is split into triangles; each is projected back, and its image-plane area counts if it overlaps the source. Observed images are cut out, and also regions where unseen images are possible, "e.g. behind bright cluster galaxies". — [arXiv:0707.2538, sec. 3.2](https://arxiv.org/abs/0707.2538); [arXiv:2003.10377, sec. 2](https://arxiv.org/abs/2003.10377)
- **GRALE, point images**: a uniform triangle grid with nothing cut out; count the back-projected triangles that overlap the estimated source, "a rough estimate of the number of images". Grids are typically 48x48 to 64x64 cells, two triangles each, and larger than the image region so distant extras are caught. — [arXiv:2003.10377, sec. 2](https://arxiv.org/abs/2003.10377)
- **No weight is chosen.** A weighted sum was tried first, but it "requires the end-user to find and specify acceptable weight values" and biases the search. The multi-objective genetic algorithm ranks by non-dominated sets instead. — [arXiv:0707.2538, sec. 3.3](https://arxiv.org/abs/0707.2538)
- GRALE says the term costs much more compute and "will be most useful for the systems with fewest sources"; with many sources it may be unnecessary. — [arXiv:2003.10377, sec. 6](https://arxiv.org/abs/2003.10377)
- For SDSS J1004+4112 the central region was excluded from the null space of systems A and B so the model was free to make central images. — [arXiv:0904.2382](https://arxiv.org/abs/0904.2382)
- **GLASS**: an unobserved image is a non-linear constraint, so it cannot enter the linear sampler. Models with spurious images are rejected afterwards by ray tracing. The authors find their gradient prior "performs much of the same function", with spurious images rare. — [Coles et al. 2014, arXiv:1401.7990, sec. 3.6](https://arxiv.org/abs/1401.7990)
- **PixeLens**: parity and image-elongation limits (1/10 to 10) "suppress a tendency for spurious images to be created in the vicinity of a nearly-merging pairs". A few "rogue models with spurious extra images" may remain; rejecting them was "not implemented". — [Saha & Williams 2004, astro-ph/0402135](https://arxiv.org/abs/astro-ph/0402135)
- **Lenstool**: the single-image penalty (section 1) is a null constraint for one source: "no other detectable image of this source". Jullo et al. say such constraints "have been neglected up to now". — [arXiv:0706.0048, sec. 2.3.2](https://arxiv.org/abs/0706.0048)
- **One-sided flux term**, the classic galaxy-scale form (0957+561 third image): chi2 = 0 if C/B < 1/30, else (C/B - 1/30)^2 / (1/150)^2, where 1/30 is the 5-sigma limit. The authors chose it because a plain Gaussian upper limit over-penalises models just under the limit. — [Grogin & Narayan 1996, astro-ph/9512156, eq. 3-1](https://arxiv.org/abs/astro-ph/9512156)

### Inferences
- Two designs avoid a hard step: Grogin & Narayan's one-sided flux term (continuous in predicted flux) and GRALE's projected-triangle count (no root-finding needed). The first fits a parametric likelihood directly.
- Masking matters as much as the penalty: GRALE cuts out bright galaxies, and Ertl et al. use a separate limit near a lens galaxy.

### Gaps
- GRALE's code could not be read (moved to a blocked host), so its exact defaults are unverified.

---

## 4. What failures or biases have been reported?

### Takeaway
Documented problems are mostly about convergence (hard rules trap or stall optimisers) and about models that fit positions while predicting images that are not there. I found no paper that measures the parameter bias caused by a given count rule.

### Cited Findings
- **Trapping with too few images.** "For some values of the model parameters not all observed images necessarily exist. This means that an image plane chi2 does not necessarily converge to the optimal parameters but is trapped in a local minimum." — [Halkola et al. 2006, astro-ph/0605470](https://arxiv.org/abs/astro-ph/0605470)
- **Slow burn-in.** Rejecting failed models "can slow the convergence of the model significantly"; many models "have to be tested and eventually rejected". — [Jullo et al. 2007, arXiv:0706.0048](https://arxiv.org/abs/0706.0048)
- **One-to-one matching needs P >= I** and "might prevent a convergence" for poor models. — [Lombardi 2024, arXiv:2406.15280](https://arxiv.org/abs/2406.15280)
- **Merged pairs.** Two images near a critical curve collapse into one prediction in the best fit. — [Chirivì et al. 2018, arXiv:1706.07815](https://arxiv.org/abs/1706.07815). Lenstool added its 30-arcsec penalty for the same situation, labelled a "bug fix". — [o_chi.c](https://raw.githubusercontent.com/tomresseguier/lenstool-perso/main/src/o_chi.c)
- **Ambiguous data.** "The total number of images that constitute a multiply imaged system may be unknown. Some of them can be demagnified and not detected, making image plane optimization delicate." Limousin et al. used source plane for this reason, while noting its "likely bias of magnification". — [astro-ph/0612165](https://arxiv.org/abs/astro-ph/0612165)
- **Good positions, wrong count.** In HE0230-2130, singular power-law models fit the four positions but always add a bright fifth image. Requiring the right count favoured cored profiles or a dark satellite, so the count carried physical information the positions did not. — [Ertl et al. 2024, arXiv:2308.05181](https://arxiv.org/abs/2308.05181)
- **Post-hoc filtering is inefficient.** Only 0-12% of samples survived. The authors note they "do not sample a distribution of candidate models, but a distribution where some models might fulfill the criterion". — [Ertl et al. 2024](https://arxiv.org/abs/2308.05181)
- **Penalties break model comparison.** Ecker et al. call the BIC of a model with the wrong count "not meaningful", because the explicit penalty applied to every chain. — [arXiv:2602.16620, sec. 3.3.2](https://arxiv.org/abs/2602.16620)
- **Counts are fragile near caustics.** Small parameter changes switch 5 to 7 images; 0.7% of samples gave six, treated as numerical or edge cases. Excluding the 1.3% would be "unlikely" to change H0. — [arXiv:2608.28430](https://arxiv.org/abs/2608.28430)
- **Many modes predict extras in flexible models.** Without the null space, GRALE solutions overlap well in the source plane but "cause many undesired images to be produced". — [arXiv:0707.2538](https://arxiv.org/abs/0707.2538)
- **An extra image may be real.** Dark substructure can add images; the expected number of anomalies depends strongly on angular resolution. — [arXiv:2511.16971](https://arxiv.org/abs/2511.16971). Dust can also hide them: CXOCY J2201 needs about 2 mag of extinction over the extra images. — [arXiv:1211.6449](https://arxiv.org/abs/1211.6449)

### Inferences
- Reported experience points towards treating the two errors differently: extras should be weighed by whether they would have been *detected*, while missing observed images need a smooth cost so a sampler can find its way back.
- The nearest thing to an even-handed test is SN 2025wny, where one team penalised extras in lenstronomy, another discarded them in GLEE, and a third ignored them. They used different data, so it is not a controlled comparison.

### Gaps
- No quantitative study found of bias in mass, slope or H0 from hard versus soft count rules.
- No published comparison found of the step sizes used (1e30, 1e15, 1e5, 100 x n), or of their effect on sampler efficiency or evidence.
