# Mesh-free source and a sine basis in RTU coordinates: trial, 2026-12-30

Trial code outside the library. Lens 1 and scripts as in `../rtu_splines`. 2 x 2 rays, full matrix.

## Model
u = RTU's own warp of a traced ray to the unit square (20 x 20 bandwidth). Source = a(u) f(u). f: Gaussian process, Matern 5/2, unit variance, length `length` in u. a(u) = 1 / (inner s + outer (1 - s))^2 with the
signal s(u) of `Adapt`, but from two Gaussian smoothings of the adapt image on the lattice (width 0.7 cells each), divided by its 20-norm: no hat functions, so no kinks. 9 free parameters: those of RTU and `length`.
- `gp`: exact, covariance of the data, no basis (the referee).
- `sine<m>`: m x m sine functions on a box 0.1 wider than the unit square on each side, prior from the spectral density (Hilbert-space GP).
The source can be negative in both.

## Rules (from the report, before any result)
1. *Positivity*: RTU without the positive-only solver. Pass: lens parameters move by at most 0.3 sd (lenses 1-3 here; 4 and 5 need data which is not in this container), and of the 12 starts of `dopt.py` at most 1 fewer reaches the best.
   Fail: the GP is a referee only.
2. *Referee*: 41 points over +-4 sd along each lens parameter. ln evidence minus that of the exact GP is constant to within 1 (a mesh) or 0.5 (sines, m = 17, 22, 28).
3. *Sines worth having*: value + gradient no slower than RTU in the same run, source error at most 1.1 times RTU's, at most 1 start fewer than RTU, step at acceptance 0.8 (metric of the best model, `accept2.py`) at least 1.25 times RTU's.

Predictions: 1 passes on the lens parameters and loses 1-3 starts. m = 28 passes 2, m = 17 fails. Second-order trajectories. Source error close to RTU's. Speed as RTU for m = 22.

## Results so far
Check: at the first model, box 0.3 wider, 28 x 28 and 40 x 40 sines are 0.14 and 0.03 below the exact ln evidence. With the box 0.1 wider the offset is 3.0 (the edge of the box).
Rule 1: RTU without the positive-only solver reaches its best from 6 of 12 starts, RTU 10 (here). FAIL on starts; lens parameters move by 0.1 sd or less. The report then keeps the GP as a referee only.
Rule 3, starts: sine22 9 of 12, one fewer than RTU: pass. Its three lost starts end at `length` 0.021-0.027, the lower end of its prior (0.02): noise fitted with very short lengths.
Source error, RTU / sine22: lens 1 0.0683 / 0.0566, lens 2 0.1038 / 0.0683, lens 3 0.0421 / 0.0317. Best lp: 1922.7 / 1925.5, 895.0 / 893.8, 9752.4 / 9784.4.
Added control `hat<m>`: the same prior and amplitude, but f interpolated bilinearly from its values at m x m lattice points. Separates the prior from the basis.

The control `hat22` has the same source errors as `sine22` (0.0545, 0.0697, 0.0319) and higher best lp (1929.4, 905.7, 9812.2): the gain is the prior, not the basis.
Added, `matern<nu>`: the library's `MaternAdaptKernel` on RTU as it is (distances on the lattice), positive-only solver on, nu 0.5 / 1.5 / 2.5, `scale` free, log-uniform over 0.038-3.8 (the lattice is about 2 wide). Question: does it keep the lower source
error and RTU's 10 of 12 starts? Rules: source error at most 0.9 of RTU's on all three lenses; at most one start fewer.

## Final results (all on simulated lenses, one noise realisation each, CPU)
Rule 2, range of ln evidence minus the exact GP, whole +-4 sd scan / within 12.5 of the peak, worst of five parameters: sine17 9.8 / 0.78, sine22 3.7 / 0.38, sine28 2.0 / 0.41, hat22 18 / 2.5, hat28 12 / 0.66.
  Sines FAIL the rule as written (0.5 over the whole scan); they pass near the peak.
Rule 3, step at acceptance 0.8, ratio to RTU (68 %): sine22 0.89 (0.83-1.09) FAIL, hat22 0.91 (0.74-1.05), matern0.5 0.81 (0.71-1.00).
`matern<nu>` against RTU + Adapt, 20 x 20, 2 x 2 rays, lens 1 / 2 / 3:
| | Adapt | Matern 0.5 | Matern 1.5 | Matern 2.5 |
|---|---|---|---|---|
| best lp | 1922.7 / 895.0 / 9752.4 | 1949.5 / 919.8 / 9823.9 | 1941.9 / 906.7 / 9799.5 | 1937.8 / 900.8 / 9784.3 |
| source error | 0.0683 / 0.1038 / 0.0421 | 0.0569 / 0.0723 / 0.0368 | 0.0595 / 0.0760 / 0.0367 | 0.0612 / 0.0782 / 0.0369 |
| starts of 12 within 1 of the best | 10 / 9 / 12 | 12 / 12 / 12 | 12 / - / - | 12 / - / - |
28 x 28, 4 x 4 rays, Adapt then Matern 0.5: lp 1912.0 / 887.6 / 9719.9, 1940.8 / 911.8 / 9790.6; source error 0.0673 / 0.0903 / 0.0403, 0.0570 / 0.0618 / 0.0326.
Matern 0.5 passes both rules of the addition (source error <= 0.9 of RTU's on every lens, no start lost).
Lens 2 at 28 x 28: its ellipticity and shear are further from the truth than with Adapt (ell_comps_1 +0.0097 against +0.0014, about 2 and 0.3 sd of the lens 1 chains); elsewhere the two are alike. Best models only, no posteriors.
Time, value / gradient (s): full matrix 20 x 20 Adapt 0.060 / 0.144, Matern 0.095 / 0.158, sine22 0.047 / 0.144; 28 x 28 0.212 / 0.475, 0.349 / 0.467; sparse 28 x 28 0.410 / 1.449, 0.489 / 1.489.

Verdict: the sines are not worth having over RTU: the better source comes from the prior, and the library's `MaternAdaptKernel` on RTU gives it with positivity and no new code.
Not tested: real lenses, posteriors, a GPU, nested sampling, `scale` priors, interferometer data.

# Lens 2 and the real lenses, 2026-12-31 (rules written before any result)
Lens 2, 28 x 28, 4 x 4 rays: 12 noise realisations (the old one, seed 2, and seeds 101-111), Adapt and Matern 0.5 on the same data; best model and its uncertainty from the curvature (`lens2.py`).
Matern passes if (a) for no lens parameter is |mean offset from the truth| / posterior sd more than 0.5 larger than with Adapt, and (b) the rms offset over the realisations is at most 1.1 times that with Adapt, median over the
five parameters. Also reported: offsets in units of the sd (should have rms 1), source errors. Then two full chains of each on seed 2.
Prediction: passes; the offset of seed 2 is noise.

Real lenses, no truth. COSMOS-Web ring (lens 4, 2010 pixels) at 20 x 20, 2 x 2 rays and 28 x 28, 4 x 4 rays; SLACS J1430+4105 (lens 5, 10545 pixels). Same data, lens-light subtraction and adapt image for both schemes (the adapt image comes from a fit with `Adapt`,
which if anything helps `Adapt`). Measures: 1. best log posterior. 2. Held-out pixels: a random third gets no weight, three folds, everything fitted again; chi squared of their prediction. 3. The 12 starts. 4. Shift of the lens parameters between the schemes in sd.
Matern passes a real lens if its held-out chi squared is lower over the three folds together (also given where the source is above 5 % of its peak), it loses at most one start, and the lens moves by at most 1 sd.
Prediction: higher log posterior, held-out slightly lower, starts not worse.

Lens 2: Matern passes both rules (12 realisations): mean offsets 0.05-0.14 sd (Adapt 0.22-0.37, all +-0.2-0.3), rms offset 0.95-1.03 times Adapt's, offsets have the size their sd says (0.8-1.1), source error 0.062 against 0.084, lower in 12 of 12.
COSMOS-Web ring, 20 x 20: Matern lp +13.6, but held-out chi squared 865 against 834 (three folds): FAILS the held-out rule. Two checks added after seeing this: (i) the same held-out test on simulated lenses 1-3, where the source error is known;
(ii) both schemes with the adapt image from the Matern fit.

Noise of the real images, measured in blank sky (median filter 15 pixels taken out): COSMOS-Web ring scatter 0.37 times its noise map, which is 0.02 everywhere, correlation of neighbours 0.30; SLACS J1430 0.66 times, 0.21-0.26. So (a) the evidence is
computed with too much noise and (b) a hidden single pixel can be guessed from the noise of its neighbours, which rewards fitting noise. The held-out test with single pixels is not fair there. Changed, after seeing it fail: hidden 5 x 5 blocks (`BLOCK=5`),
and the noise map times 0.6 (a chi squared near the number of pixels) as well as unscaled. Single pixels on simulated lenses, all / source region, Matern minus Adapt: lens 1 -4 / -13, lens 2 +5 / -21. The rule stays: total over three folds.

Blocks, Matern minus Adapt in held-out chi squared: simulated lens 1 -44, lens 2 -188 (right winner); COSMOS-Web ring +141 (folds +174, 0, -32), with 0.6 times the noise +1563 (+1660, -54, -44): one fold decides. Added: tilings 11-15 at 0.6 times the noise
(15 more folds), and the swapped adapt image. To report: total, median per fold and number of folds won.

COSMOS-Web ring, 0.6 times the noise, 18 folds of blocks: Matern better in 13, median -12, but total +4763 because of three folds (+1660, +1953, +1750). These are the three which hide most of the bright light of the source (0.80, 0.83, 0.94 of the light above
half the peak; all others 0.57 or less): no image of the two brightest knots is left, and both schemes guess it far too bright, Matern more. Without them: 13 of 15, total -601, 1.641 against 1.702 per pixel. By the letter of the rule (total) Matern FAILS on this lens;
the split into two kinds of folds was made after seeing them. Starts: 10 of 12 for both.

## Final results, lens 2 and real lenses
Full posteriors of lens 2, seed 2, 28 x 28 (two chains each of 80 draws, R-hat up to 1.05), mean offset from the truth in sd: Adapt 0.09, -1.27, -0.09, 0.03, -1.19; Matern -0.48, -2.04, 0.66, 0.80, -1.81. Shift between them 0.5-0.7 sd. Matern is further off in this one noise
realisation; over the 12 realisations its mean offsets are 0.05-0.14 sd and its rms offsets equal Adapt's.
SLACS J1430+4105, 0.88 times the noise, 20 x 20: lp +118 (28 x 28: +149); blocks: Matern better in 6 of 6 folds, 1.691 against 1.773 per pixel (-1740); lens moves by at most 0.10 sd (28 x 28: 0.13); starts: one of 12 (number 11) ends in another peak with either scheme,
the other 11 are within 0.9 (Adapt) and 1.2 (Matern) of the best. PASSES.
COSMOS-Web ring at 28 x 28, 4 x 4 rays: lp +13, lens moves by at most 0.17 sd. At 20 x 20: +8 (0.6 times the noise), at most 0.25 sd. Held-out rule FAILS by the letter (see above). Swapped adapt image: the same picture (7 of 9 folds, the same bad one).
Not tested: a GPU, nested sampling, the SLaM pipeline, noise maps corrected for the correlation, more real lenses. The noise scalings 0.6 and 0.88 were chosen so that chi squared is near the number of pixels.

## Correction of 2026-12-31: the noise maps
Single pixels say too little about drizzled images. Scatter of the mean of n x n blocks of blank sky over what the noise map predicts for independent pixels (`noise_blocks.py`), n = 1 / 2 / 4 / 8:
F115W 0.68 / 0.90 / 1.02 / 1.24, F150W 0.67 / 0.89 / 1.01 / 1.30: these maps allow for the correlation and are fine. F277W 0.30 / 0.39 / 0.42 / 0.53, F444W (= the top-level image) 0.36 / 0.47 / 0.56 / 0.60: too large at every size;
99.75 % and 99.55 % of their pixels are exactly 0.02, a floor. SLACS J1430+4105: 0.86 / 1.30 / 2.24 (larger blocks hold residual light): NOT too large, and the 0.66 quoted above came from a median filter of 15 pixels which also took out noise.
So the SLACS runs with 0.88 times the noise had no good reason; repeated with its own noise map, 20 x 20: lp +120.8, lens moves by at most 0.12 sd, blocks better in 3 of 3 folds (-996; 1.322 against 1.417 per pixel). PASSES as before.
The factor 0.6 for the COSMOS-Web ring agrees with its largest blocks.
