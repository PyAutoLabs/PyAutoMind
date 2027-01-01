# Numerical experiments: which image-position likelihood ranks lens models correctly when image numbers differ

All results below are my own runs (31 Dec 2026) on PyAutoLens commit cf2745f2c. Scripts and tables are in the `experiments` folder beside this file; links are relative. Names used throughout:

- **PairAll** = `al.FitPositionsImagePairAll`. **Repeat_magfilter / penalize / ignore** = `al.FitPositionsImagePairRepeat` with each policy (filter limit |mu| = 0.1). **Pair_hungarian** = `al.FitPositionsImagePair`. **Source_tensor / SourceSolved** = `al.FitPositionsSource` / its solved form.
- **Det** = candidate detection likelihood: exact sum over partial one-to-one assignments, p = p_max / (1 + (mu_lim/|mu|)^k). Default here: p_max 0.99, mu_lim 0.5, k = 4, no spurious-point term. If a datum has no image left it pays 1e-3 x N(d; nearest image), so the value stays finite when the model has too few images. **Det_strict** drops that fallback (value -inf when images < data).
- **Det_kappa** = Det with a uniform spurious-point density kappa = 0.01 / 64 arcsec^2 = 1.6e-4 per arcsec^2 (Lambda = 0.01 over the 8" x 8" solver box). **Det_lam0.001 / 0.01** = density 1e-3 / 1e-2 per arcsec^2.
- **Det_kappa_broad** = Det_kappa with N(sigma) replaced by 0.95 N(sigma) + 0.05 N(0.5") (the coordinator's variant). **Det_broad** = the same without kappa. **Det_tail** = my variant: spurious density 1e-3 / (1 + (distance to nearest image / 0.1")^2).

**Set-up.** Isothermal ellipse (Einstein radius 1.2-1.8"), sigma = 0.005", sources drawn at random and kept if they give the wanted scenario; two-galaxy lenses add an isothermal sphere of 0.2-0.6" at a known centre 0.6-1.4" away. 12 scenarios x 10 lenses = 120 data sets. Images come from the certified solver at |mu| > 0.02 in a +-4" box; the existing classes then see only |mu| > 0.1 (their shipped solver default) unless a name says `_t0.02` or `_t0.5`.

**Method.** For each data set I sampled the source-plane posterior (all data, plus every leave-one-out subset) with a tempered particle sampler, solved the image plane for all ~4800 particles, and re-weighted with each likelihood. That gives, on identical models, the best model with the right and the wrong image number, posterior probabilities, widths and evidences. "Image number" counts images with |mu| > 0.5 (0.2 for the faint-image-missing scenario). In addition: 3000 random wrong models per data set (1500 prior draws, 1500 jittered truths), and blind optimiser runs. "Truth rejected" means ln L(truth) is more than 13 below the best model found (about the 99.9% level for 8 parameters).

## Is the implementation correct?

### Takeaway
Yes, to rounding error for the existing image-plane classes and the assignment sum, and to about 1e-8 for the source-plane classes.

### Cited Findings
- NumPy copies of all existing classes agree with the library on 200 model/data pairs: 1.6e-15 relative (image-plane classes), 9.6e-9 (source plane), 4.5e-9 (source plane, solved) — [check.txt](experiments/check.txt), [check.py](experiments/check.py)
- The subset recurrence agrees with a literal sum over all partial matchings (up to 1546 matchings) to 1.1e-15 in 2182 cases; 378 more could not be checked because the brute-force sum underflows — [check.txt](experiments/check.txt)
- The JAX version agrees with the NumPy version to 8e-16, including the broad component — [jax_log.txt](experiments/jax_log.txt), [det_jax.py](experiments/det_jax.py)
- PairAll normalises each 2-D position with the 1-D constant log(sqrt(2 pi) sigma). It is a constant per data set, so it does not affect ranking, but it shifts absolute evidences — [check.py](experiments/check.py) (the match needs half the 2-D constant)

### Inferences
- Differences between likelihoods below come from the likelihoods, not from the solver or from different model samples.

### Gaps
- Multi-plane lenses, cores (central images), shear and NFW haloes were not run.

## Which likelihood ranks the truth correctly?

### Takeaway
No existing class works in all scenarios. The distance penalties (magnification_filter, penalize) reject the truth whenever a real image that passes their limit is unobserved. PairAll, ignore, Hungarian and source-plane never reject the truth for a missing image, but they barely resist extra images. The detection likelihood handles both. Only versions with a spurious-point term survive a spurious observed position.

### Cited Findings
Cell = data sets of 10 in which the truth is rejected / mean posterior probability of a wrong image number. `*` = probability unreliable (the likelihood peaks away from every sampled model); the rejection count is still valid. Full table (more variants, margins, solved forms): [tables.md](experiments/tables.md), [results.csv](experiments/results.csv)

| scenario (10 lenses each) | PairAll | Repeat_magfilter | Repeat_ignore = Hungarian = Source_tensor | Det | Det_kappa | Det_kappa_broad |
|---|---|---|---|---|---|---|
| quad, clean | 0 / 0.00 | 0 / 0.00 | 0 / 0.00 | 0 / 0.00 | 0 / 0.00 | 0 / 0.00 |
| double, clean | 0 / 0.10 | 0 / 0.01 | 0 / 0.25 | 0 / 0.00 | 0 / 0.01 | 0 / 0.01 |
| quad, faint image missing (mu 0.54-0.99) | 0 / 0.00 | **10** / 0.80* | 0 / 0.00 | 0 / 0.00 | 0 / 0.00 | 0 / 0.00 |
| quad, bright image missing (mu 3-8) | 0 / 0.00 | **10** / 0.20* | 0 / 0.00 | 0 / 0.00 | 0 / 0.00 | 0 / 0.03 |
| quad + spurious position | **10** / 0.10* | **10** / 0.10* | **10** / 0.10* | **10** / 0.10* | 0 / 0.00 | 0 / 0.00 |
| double + spurious position | **10** / 0.90 | **10** / 0.70* | **10** / 0.90 | **10** / 0.90 | 6 / 0.10 | 6 / 0.29 |
| two-galaxy quad, faint extra image unseen | 0 / 0.14 | **10** / 0.00 | 0 / 0.17 | 0 / 0.10 | 0 / 0.10 | 0 / 0.10 |
| two-galaxy quad, faint image seen | 0 / 0.02 | 0 / 0.02 | 0 / 0.02 | 0 / 0.02 | 0 / 0.02 | 0 / 0.02 |
| two-galaxy double, faint extra image unseen | 0 / 0.12 | **10** / 0.04 | 0 / 0.23 | 0 / 0.04 | 0 / 0.04 | 0 / 0.04 |
| two-galaxy double, faint image seen | 0 / 0.18 | 0 / 0.09 | 0 / 0.32 | 0 / 0.13 | 0 / 0.13 | 0 / 0.14 |
| source just inside caustic (quad) | 0 / 0.00 | 0 / 0.00 | 0 / 0.00 | 0 / 0.00 | 0 / 0.00 | 0 / 0.00 |
| source just outside caustic (double) | 0 / 0.37 | 0 / 0.00 | 0 / 0.68 | 0 / 0.00 | 0 / 0.01 | 0 / 0.01 |

- Size of the failure of the distance penalties: median ln L deficit of the truth is 39,991 (bright image missing), 69,308 (faint image missing) and 14,388 / 15,943 (two-galaxy quad / double, faint image unseen). The "penalize" policy gives the same numbers, because the shipped solver limit (0.1) equals the filter limit — [tables.md](experiments/tables.md)
- Raising the filter limit to |mu| = 0.5 fixes the two-galaxy cases (0/10 and 0/10 rejected), but not the missing quad image (10/10) or the bright image (10/10) — [tables.md](experiments/tables.md)
- PairAll separates right from wrong image number by only about 1.3-1.5 in ln L when the data are a double (median margin 1.40 clean, 1.34 near a caustic); the source-plane, ignore and Hungarian forms by about 0 (0.03 and -0.04). Det: 6.5 and 5.0 — [tables.md](experiments/tables.md)
- PairAll with a solver limit of |mu| > 0.5 rejects the truth in 10/10 data sets where a faint image (|mu| 0.1-0.5) *is* observed: the solver has removed the image that explains the datum — [tables.md](experiments/tables.md)
- Random wrong models: prior draws and jittered truths with the wrong image number essentially never beat the truth for PairAll, ignore, Hungarian or Det when no spurious point is present (at most 1 model in a scenario, by 0.2). With magnification_filter they do: 431 of 14,319 prior draws (bright image missing), 445 of 14,157 (faint image missing), and near the truth by up to 8.9e4 in ln L — [tables.md, last table](experiments/tables.md)
- Solved source centres: the conclusions are the same as with free centres in every scenario without a spurious point (for doubles SourceSolved prefers a wrong image number at best fit in 9/10, by a median 0.3, with the same posterior probabilities). With one, the solved centre is dragged by it, so a spurious-point term no longer rescues the fit: Det_kappa solved rejects the truth in 5/10 quads and 10/10 doubles — [tables.md](experiments/tables.md)

### Inferences
- "Double + spurious" is a real ambiguity, not a bug: a quad with one unseen image explains three points. A quad wins on best ln L by about 11-13 in most lenses, but not on evidence (Det_kappa: 0.10 posterior probability for too many images). Rank models by evidence, not by best fit, in this case.
- With 8 numbers from a clean quad, positions alone fix the model and every likelihood gives the same answer. The choice matters for doubles, three-image data, two-galaxy lenses and bad data.
- Some of the "wrong number" probability in the two-galaxy rows (0.02-0.10, all likelihoods) is only the faint image moving across my |mu| = 0.5 counting limit.

### Gaps
- Models that explain none or only n-2 of the data are not in the particle sets. The first case is bounded below ("Sensitivity"); the second is not.
- 10 lenses per scenario: "0/10" only excludes failure rates above about 26% (95%).

## What happens to a search started far from the answer?

### Takeaway
A spurious-point term breaks blind searches: 0 of 21 runs reached the truth. The broad component repairs part of this (6 of 21), and annealing the noise helps more. The suggested broad component helps the search and mostly leaves the core of the posterior alone, but it fattens the tails.

### Cited Findings
Differential evolution, 64 members x 150 generations, same starting models for all likelihoods, 3 lenses per scenario — [blind.md](experiments/blind.md), [blind_all.csv](experiments/blind_all.csv), [blind.py](experiments/blind.py)

| likelihood | runs reaching ln L(truth) - 1, of 21 (7 scenarios) | comment |
|---|---|---|
| PairAll | 20 | the 3 quad + spurious runs "succeed" by fitting a wrong model |
| Repeat_ignore | 20 | same |
| Repeat_magfilter | 21 | but 12 of these beat the truth by thousands (wrong optimum: faint / bright missing, spurious, two-galaxy unseen) |
| Det | 18 | 3 spurious runs as above |
| Det_kappa | **0** | stuck 26-62 below the truth |
| Det_tail | **0** | stuck 19-60 below |
| Det_kappa_broad | 6 | all doubles; quads stuck 5-20 below, but often with the right image number |

- With annealed noise (0.2" to 0.005"; no extra lens solves) on 5 galaxy-scale scenarios x 3 lenses: Det_kappa 6/15, Det_kappa_broad 11/15, Det 14/15 (3 of these 14 are the spurious data sets, where Det's optimum is wrong) — [blind.md](experiments/blind.md), [anneal.py](experiments/anneal.py)
- Gradients confirm the cause: for 152 of 300 test models (150 prior draws, 150 near the truth) the gradient of Det_kappa and Det_lam0.001 is zero to 1e-8. With the broad component it is 0 of 300 — [jax_log.txt](experiments/jax_log.txt)
- Beyond about 6 sigma a kappa term also mis-ranks poor models. Probability that a near-truth model with the right image number scores above one with the wrong number: clean quad 0.49 (Det_kappa) against 0.998 (Det, PairAll) and 0.99 (Det_kappa_broad); inside a caustic 0.31, 0.999 and 0.85 — [tables.md, last table](experiments/tables.md)
- Harm done by the broad component (posterior width relative to Repeat_ignore, central 68% / standard deviation): clean quad 1.00 / 1.26, bright image missing 1.38 / 6.8, faint image missing 1.06 / 2.1 — [widths.md](experiments/widths.md)

### Inferences
- Once everything is unmatched, the only thing left in the likelihood is the product of (1 - p_j), so models with *fewer* images score higher. That explains the values below 0.5.
- 0.05 N(0.5") is itself a density of about 0.03 per arcsec^2 near an image, about 200 times kappa. So with the broad component a datum misplaced by up to about 0.5" costs only about 12 in ln L, less than kappa charges. This explains the wide tails.
- Practical order: search with a likelihood without a spurious term (Det with the nearest-image fallback, or PairAll), or anneal sigma; then score with the spurious term if it is needed.

### Gaps
- Differential evolution is not nested sampling; no Nautilus/dynesty run was made. 3 lenses per scenario is a small sample.
- Only one broad setting (5%, 0.5") was tried.

## How large are the jumps, and are gradients finite?

### Takeaway
The distance penalties jump by 1e3-3e5 in ln L. PairAll jumps by at most n ln 2 (1.39 for a double). Det has no jump at the magnification limit and a bounded jump of -2 ln(1 - p_max) at a fold. All gradients tested were finite.

### Cited Findings
Change of ln L across the event, median [min, max] — [jumps.md](experiments/jumps.md), [jumps.csv](experiments/jumps.csv), [jumps.py](experiments/jumps.py)

| likelihood | pair appears, data a double (10 events) | faint image crosses mu = 0.1 (16 events) |
|---|---|---|
| PairAll | -1.39 [-1.39, -0.81] | -0.81 [-0.89, -0.81] |
| Repeat_magfilter / penalize | -84,619 [-337,082, -44,275] | -11,705 [-36,185, -3,408] |
| Repeat_ignore / Hungarian | 0 | 0 |
| Det, p_max 0.9 / 0.99 / 0.999 | -4.61 / -9.21 / -13.82 | 0 |

- The smaller values in the pair column (-0.81, -4.61) are events where the solver counted one new image, not two, at the instant of the event — [jumps.csv](experiments/jumps.csv)
- A faint image crossing the solver limit |mu| = 0.02 changes Det by about 2.5e-6 — [jumps.csv](experiments/jumps.csv)
- Raising the filter limit only moves the jump: at |mu| = 0.5 it is -11,792 (4 events) — [jumps.md](experiments/jumps.md)
- When a pair *vanishes* far from the observed pair (quad data, 10 events), ln L of Det_kappa goes *up* by 6.9 (median). With the broad component it goes down by 8.3, as it should — [jumps.md](experiments/jumps.md)
- Values and gradients (forward and reverse mode) were finite for 300/300 models for PairAll, the three Repeat policies, both source-plane forms, solved PairAll and all Det variants tested. Forward gradients match finite differences to 1e-10 (existing) and 1e-7 to 2e-5 (Det) — [grad.csv](experiments/grad.csv), [grad2.csv](experiments/grad2.csv)

### Inferences
- The jump at a fold cannot be removed by any function of |mu|: both new images have very large |mu|. It is small enough for a sampler at p_max = 0.99, but a gradient method sees no warning of it.

### Gaps
- Two merging images closer than the resolution would be seen as one blended image. None of the likelihoods models this, and it was not tested.
- Gradients were tested on a clean quad only.

## How informative is "no image seen here"?

### Takeaway
Very informative for doubles, and not at all for clean quads. For the satellite mass it adds little once the limit is honest (|mu| = 0.5).

### Cited Findings
Median ratio of the central-68% half width to that of Repeat_ignore, which ignores extra images — [widths.md](experiments/widths.md)

| data | width with ignore | PairAll | Det (mu_lim 0.5) | Det (mu_lim 0.1) | magfilter (mu 0.1) |
|---|---|---|---|---|---|
| Einstein radius, double | 0.129" | 0.65 | 0.55 | 0.58 | 0.58 |
| Einstein radius, double near caustic | 0.200" | 0.72 | 0.23 | 0.23 | 0.23 |
| Einstein radius, clean quad | 0.0041" | 1.00 | 1.00 | 1.00 | 1.00 |
| Satellite radius, two-galaxy double | 0.303" | 0.85 | 0.87 | 0.60 | 0.58 |
| Satellite radius, two-galaxy quad | 0.049" | 1.06 | 0.99 | 0.65 | 0.41 |

- The tighter satellite values at a limit of 0.1 are wrong, not better: the truth is then off by 3.8 (magfilter, quad), 3.0 (magfilter, double), 1.7 (Det 0.1, quad) and 2.8 (Det 0.1, double) standard deviations rms, because the unseen image really had |mu| = 0.15-0.50. Det at 0.5: 0.8 (quad) and 1.8 (double) — [widths.md](experiments/widths.md)
- A real, observed faint image fixes the satellite radius to about 0.0035" in both two-galaxy cases — [widths.md](experiments/widths.md)

### Inferences
- The gain comes from excluding models that would show extra bright images. PairAll already captures part of it for doubles through 1/m^n.
- An "unseen" image constrains the satellite only as well as the detection limit is known. A limit set too faint gives a biased mass with a small error bar.

### Gaps
- The scenarios were selected to have an unseen image at |mu| 0.1-0.5, so the rms offsets are for that selection, not for a typical population. With 10 lenses, an rms of 1.8 (Det, double) against 1.3 (ignore) is not a clear difference.
- No limit in flux units: a magnification limit is only right for a known source flux.

## Sensitivity to p_max, mu_lim, width and spurious density; suggested defaults

### Takeaway
My results support p_max = 0.99 and Lambda = 0.01 per solver field (about 1.6e-4 per arcsec^2) as defaults, with the condition that kappa must not be larger than about 1e-3 per arcsec^2. mu_lim matters most and must follow the data. The support for 0.99 over 0.9 is weak.

### Cited Findings
- p_max: ranking is right for all three values in every scenario without a spurious point. Mean probability of too many images near a caustic is 0.03 at p_max 0.9 and 0.00 at 0.99 and 0.999; for a clean double 0.01, 0.00, 0.00. A missing bright image never rejects the truth — [tables.md](experiments/tables.md)
- p_max and kappa interact. With a bright image missing, probability of too few images: 0.00 (p_max 0.99, kappa 1.6e-4), 0.03 (0.99, 1e-3), 0.15 (0.999, 1e-3), 0.17 (0.99, 1e-2), 0.03 (0.9, 1e-2) — [tables.md](experiments/tables.md)
- kappa = 1e-2 per arcsec^2 is too large: probability of too few images 0.28 (double near caustic) and 0.13 (clean double) — [tables.md](experiments/tables.md)
- Mass in models that fit none of the data, relative to the fitted solution: median log-odds -16 (clean double) and -37 (clean quad) at kappa 1.6e-4, but -7.7 and -21 at 1e-2; the worst two-galaxy double reaches -0.5 at 1e-2, and the worst clean double -0.5 with the broad component (5 of 840 data set / variant combinations come within 1 of parity) — [plateau.csv](experiments/plateau.csv), [plateau.py](experiments/plateau.py)
- mu_lim: 0.5 and 1.0 behave alike on unseen faint images. 0.1 biases the satellite (above). Slope k = 2, 4, 8 changes no conclusion — [tables.md](experiments/tables.md), [widths.md](experiments/widths.md)
- Even the small kappa fattens tails when the data barely constrain the model: satellite radius with three observed images has a standard deviation 2.8 times larger (68% width 0.98). Det_tail gives 1.26 — [widths.md](experiments/widths.md)

### Inferences
- Suggested defaults: p_max = 0.99, k = 4, mu_lim = the real detection limit of the data (0.5 if unknown), finite nearest-image fallback, no spurious term by default. Offer kappa = 0.01 / field area as an option when a position is doubtful, with an annealed or two-stage search.
- Where these defaults fail: a spurious point without the kappa option (10/10 wrong); a double plus a spurious point even with it (ambiguous); solved centres with a spurious point; mu_lim set fainter than the data allow; blind searches with kappa on.
- If the class is not replaced, the smallest useful change is to the *default policy of the Repeat class*: its distance penalty rejected the truth in all 40 data sets with an unseen real image above |mu| 0.1. A fixed cost of -ln(1 - p) per unmatched image has no such failure.

### Gaps
- p_max = 0.99 is supported as "safe", not as "best": the data sets had at most one unseen bright image. Two unseen bright images would cost 9.2 and were not tested.
- sigma was fixed at 0.005". The cost of dropping a datum scales as ln[p / (2 pi sigma^2 kappa)], so a larger sigma weakens the protection.

## Cost per evaluation

### Takeaway
Negligible next to the lens-equation solve for up to about 6 images if only the 8-12 brightest model images are kept; it doubles with each further image.

### Cited Findings
Microseconds per model, one CPU core, batch of 32, compiled JAX, images already solved, 40 image rows — [cost.csv](experiments/cost.csv)

| observed images | PairAll | Repeat_magfilter | Det, all rows | Det, 8 brightest |
|---|---|---|---|---|
| 2 | 3.1 | 2.1 | 3.8 | 2.2 |
| 4 | 4.6 | 3.1 | 6.1 | 3.7 |
| 5 | 3.2 | 4.1 | 37 | 8.8 |
| 6 | 4.1 | 3.9 | 97 | 21 |
| 8 | 5.0 | 5.0 | 622 | 132 |

- Solve + likelihood for a quad: 1883 us with PairAll, 1767 us with Det (8 brightest), 1825 us with Det (all rows). The differences are timing noise — [cost.csv](experiments/cost.csv)
- With 134 image rows, Det on all rows costs 2052 us at 8 observed images, against 158 us for the 8 brightest — [cost.csv](experiments/cost.csv)

### Inferences
- Keep the brightest 8-12 images before the recurrence. For many-image cluster sources (more than about 10 observed images of one source) use an approximation.

### Gaps
- Other jobs were using the machine, so timings are the best of repeated runs and good to perhaps 30%. No GPU timing.

## Limitations of the whole study

### Takeaway
Small, idealised samples; strong for failures (10/10), weak for rates.

### Cited Findings
- The certified solver flagged under 1% of particles in 112 of 120 data sets. In 8 "quad + spurious" sets it flagged 1.5-67%, and those particles were left out — `flag` values in [gen_log.txt](experiments/gen_log.txt)
- Where a table shows effective sample size near 1 (the distance penalties with an unseen image; all likelihoods without kappa on spurious data), posterior widths and probabilities are meaningless and only "truth rejected" should be used — [tables.md](experiments/tables.md)

### Inferences
- The model fitted always had the true mass-profile family. With a mismatched profile, true images move by many sigma and every hard penalty will do worse than here.

### Gaps
- Not covered: cluster scale, several sources, fluxes or time delays, model mismatch, real data.
