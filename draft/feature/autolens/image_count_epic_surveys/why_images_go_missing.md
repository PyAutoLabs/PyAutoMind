# Why the observed number of lensed images differs from the number a correct model predicts

Conventions. µ = signed macro-magnification of one image. "Flux ratio" = image flux / flux of the brightest observed image. Text marked **[ESTIMATE]** is this researcher's own arithmetic or judgement, not a published number. Papers were read as arXiv full text (searched for the relevant passages, not read end to end).

**Summary table (sources are in the sections below)**

| Cause | How common | Typical size | Evidence that separates it from a wrong model |
|---|---|---|---|
| Central (odd) image, galaxy lens | Predicted for nearly every lens; detected in 2 of ~200 doubles, 0 of ~50 quads | flux ratio 0.004-0.007 when seen; <1e-4 to 1e-3 limits; models span ~6 decades | Predicted at a maximum (both Hessian eigenvalues negative), within ~0.05-0.2 arcsec of the lens centre, µ << 1 |
| Central image, group/cluster | Not rare; several known | flux ratio 0.003-0.004 (SDSS J1004+4112); much brighter in cored clusters | Under the BCG; existence can differ between posterior samples |
| Extra image from a second lens/satellite | ~3% of lenses with 3 or 5 visible images (theory) | seen cases µ ~ 1-2, or about half the faintest normal image | Sits next to a visible galaxy; vanishes for a small change in that galaxy's mass |
| Faint counter-image just inside the caustic | 33% (unbiased) or ~10-18% (biased) of SIS doubles have flux ratio <0.1 [ESTIMATE] | flux ratio → 0 at the outer (cut) caustic | Predicted saddle, close to the lens, µ falls steadily with source position |
| Microlensing | Universal for compact sources | saddles >1 mag faint half the time (one published case); up to factor ~10-12 | Position still right; lines/radio/mid-IR less affected; varies over years |
| Dust | Median small | ΔE(B-V) 0.04-0.06 | Colour dependent; absent in radio/IR |
| Hidden by lens light, blend, field edge | Common in clusters | - | Predicted position lies on a bright galaxy, off the footprint, or within a PSF of another image |
| Not arrived / faded | Common for SNe | delays from <1 day to ~20 yr | Predicted arrival phase at the epoch observed |
| Wrong identification | Clusters: a few % of systems in the best data [ESTIMATE] | offsets up to 8 arcsec | One system dominates χ²; colours/redshift disagree; jackknife prediction misses |

## 1. Demagnified central (odd) images

### Takeaway
A correct galaxy-scale model will almost always predict an unseen central image, with |µ| usually 1e-5 to 1e-2, so it should never be penalised by default. Group and cluster cores can be shallow enough to show it, at roughly 0.3-1% of the brightest image or occasionally much brighter.

### Cited Findings
**Expected magnifications**
- Mock lenses built from 73 real nearby early-type galaxies give central-image magnifications spanning "some six orders of magnitude". Some galaxies with diffuse cores give µ ≳ 0.1, but µ ≲ 0.001 is more common. Two-image lenses tend to have brighter central images than quads — [Keeton 2003](https://arxiv.org/abs/astro-ph/0206243)
- One example galaxy has median µ = 0.0019 and mean 0.0053. Sample means run from 1.8e-5 (NGC 221) to 0.19 (NGC 5273), and two galaxies never form a central image. The image forms inside the radial critical curve, median radius ~200 pc — [Keeton 2003](https://arxiv.org/abs/astro-ph/0206243)
- Later summary of the same work: "for most lensing galaxies" the demagnification is 1e-3 to 1e-5 — [Quinn et al. 2016](https://arxiv.org/abs/1604.00173)
- A supermassive black hole either destroys the central image or adds a second, saddle-point one — [Rusin, Keeton & Winn 2005](https://arxiv.org/abs/astro-ph/0412034). An offset black hole can give three central images (seven in total for a quad) — [Perera et al. 2023a](https://arxiv.org/abs/2304.03795)
- Simulation for B1030+074 using Virgo-galaxy profiles: in ~45% of cases the black hole makes the image unobservable (10-20 orders of magnitude). In most other cases the third image has 1e-4 to 1e-1 of the brightest image's flux. Fewer than 10% are anomalously bright — [Quinn et al. 2016](https://arxiv.org/abs/1604.00173)

**Detections**
- Only 2 of about 200 known doubles have an observed central image (PMN J1632-0033 and PKS 1830-211). None of ~50 quads with an isolated galaxy lens has one, in optical, radio or ALMA data — [Perera et al. 2023a](https://arxiv.org/abs/2304.03795)
- PMN J1632-0033: image C has 0.41% of the flux of image A, lies within ~30 mas of the lens centre, and near-isothermal models give µ_C = 0.0082. It was confirmed by a constant flux ratio from 1.7 to 43 GHz, with slight absorption at 1.7 GHz — [Winn et al. 2004](https://arxiv.org/abs/astro-ph/0312136)
- PKS 1830-211: a third image ~140 times weaker than A and B in ALMA data, with a matching spectral index — [Muller et al. 2020](https://arxiv.org/abs/2008.08395)
- SDSS J1004+4112 (cluster): fifth image 0.2 arcsec from the BCG centre, E/A = 0.003 (ACS) and 0.004 (NICMOS) — [Inada et al. 2005](https://arxiv.org/abs/astro-ph/0503310); confirmed by a C IV line — [Inada et al. 2008](https://arxiv.org/abs/0808.1769)
- SPT-CLJ2011-5228 (z=1.06 cluster): a *bright* central image, which requires a shallow central density — [Collett et al. 2017](https://arxiv.org/abs/1703.08410)
- Central images in group and cluster lenses are "not uncommon", unlike galaxy lenses — [Hezaveh et al. 2015](https://arxiv.org/abs/1501.01757)

**Upper limits**
- 11 CLASS two-image systems: none seen to ~50-100 µJy/beam. B1030+074: brightest-to-faintest ratio >1000 (180 µJy), later improved to ~10^-3.9 of the brightest image — [Quinn et al. 2016](https://arxiv.org/abs/1604.00173)
- SDP.81 (quad, ALMA): 3σ limit 30 µJy against a total lensed 37.7 mJy, i.e. 8e-4 of the total — [Tamura et al. 2015](https://arxiv.org/abs/1503.07605). The compact central emission there is the lens galaxy's own AGN, not an image — [Wong et al. 2015](https://arxiv.org/abs/1503.05558)

**The central image is uncertain even between good models**
- SN Encore (cluster MACS J0138): one team's model predicts the central fifth image in only ~15% of its MCMC samples, while another team finds five or more images in 100% of samples — [Suyu et al. 2025](https://arxiv.org/abs/2509.12319)

### Inferences
- The number of images a model predicts depends on the assumed centre. A singular isothermal model has no central image; adding a small core creates one without changing the visible images. A count-based penalty would therefore penalise a harmless parametrisation choice.
- Classify predicted images by type. A maximum with µ below the flux limit carries no information; a maximum *above* the flux limit is real evidence that the core is too shallow (this is how the published limits are used).
- Central compact emission is not proof of an image: it may be the lens AGN (SDP.81; also component E of B2045+265, whose radio spectrum does not match the images — [McKean et al. 2007](https://arxiv.org/abs/astro-ph/0611215)).

### Gaps
- No single published distribution of central-image magnification for clusters was found. The absolute magnification of the SPT-CLJ2011 central image was not extracted.
- PKS 1830-211 has complex foreground structure; the lens centre in recent models is itself taken from the third image.

## 2. Extra faint images beside a satellite or cluster member

### Takeaway
Extra images from secondary galaxies are real and have been seen, usually at |µ| ~ 1 or more because fainter ones are missed. They affect a few percent of galaxy lenses, but their existence is very sensitive to the small galaxy's mass, so their absence is weak evidence against the overall model.

### Cited Findings
- Adding satellites raises the expected quad fraction from ~21% to ~35-40%, and gives a ~3% contribution from lenses with 3 or 5 visible images. The effect is dominated by satellites with ~20% of the main lens luminosity — [Cohn & Kochanek 2004](https://arxiv.org/abs/astro-ph/0306171)
- About 25% of CLASS lenses have a luminous satellite within ~5 kpc/h (projected); simulations give ~11% for galaxy-sized haloes and 17-25% for groups — [Bryan et al. 2008](https://arxiv.org/abs/0809.3134)
- PS J0630-1201: two lens galaxies, four images plus a visible fifth. A model fitted to only four images predicted the fifth near the right place with about half the flux of image D — [Ostrovski et al. 2018](https://arxiv.org/abs/1709.08975)
- SN Winny (SN 2025wny): two lens galaxies, five observed images; the faintest has |µ| ≈ 1.6 and the brightest ≈ 10. The same lens configuration can also make **two further magnified images that are not seen**, and excluding those models tightens the mass parameters — [Ecker et al. 2026](https://arxiv.org/abs/2602.16620)
- PMN J0134-0931: two lens galaxies; one source is imaged five times and a second three times, two of those three being too faint to detect — [Keeton & Winn 2003](https://arxiv.org/abs/astro-ph/0302366)
- J0457-7820: three quasar images and no fourth down to 1% of image B. The authors propose a genuine three-image configuration between two galaxies — [Lemon et al. 2023](https://arxiv.org/abs/2206.07714)
- Observed clusters produce small-scale (member-galaxy) strong lensing more than ten times as often as simulations predict — [Meneghetti et al. 2020](https://arxiv.org/abs/2009.04471)
- Abell 370: images 15.6 and 15.7 lie too close to a cluster member to be seen in imaging. They were found only by following the model's prediction into narrow-band data — [Lagattuta et al. 2019](https://arxiv.org/abs/1904.02158)
- MACS J0138: predicted image multiplicity is "very sensitive" to the mass of one member galaxy near a critical curve — [Ertl et al. 2025](https://arxiv.org/abs/2503.09718)

### Inferences
- **[ESTIMATE]** For a singular isothermal perturber with Einstein radius b_s, the source-plane region that gains one extra image has area exactly π b_s² (the "cut" maps from the perturber centre, whatever the surrounding shear). Relative to the main lens this is (b_s/θ_E)²: 1% for b_s = 0.1 θ_E, 4% for 0.2 θ_E. The extra image's µ goes to zero at the edge of that region, so many are faint.
- In a cluster with tens of modelled members and tens of sources, some correct-model predictions of member-induced images are expected. A hard "same number of images" rule would then act mainly on member masses that the data barely constrain.
- Evidence for this cause: the extra image is within ~1-2 b_s of a catalogued galaxy, and disappears when that galaxy's mass is lowered within its scatter.

### Gaps
- No published distribution of extra images specifically with |µ| = 0.1-1 beside satellites was found, and no survey completeness for them. The observed examples are biased bright.

## 3. Faint counter-images near a caustic; flux anomalies from microlensing, substructure and dust

### Takeaway
Position-based models predict macro-fluxes good to only ~20-50% for compact sources, with tails to a factor of ten. A detectability test on flux must therefore be soft, especially for saddle images.

### Cited Findings
**Microlensing**
- A saddle image with macro µ = 9.5 and a 4:1 ratio of smooth to stellar mass spends **half its time more than 1 mag fainter than predicted**. Saddles are much more affected than minima; minima cannot fall below µ = 1 but saddles have no lower limit — [Schechter & Wambsganss 2002](https://arxiv.org/abs/astro-ph/0204425)
- Most extreme quasar case, SDSS J0924+0219: image D (a saddle) is a factor of 12 fainter than smooth models expect, and was found only after subtracting the other three. Microlensing can explain it — [Keeton et al. 2006](https://arxiv.org/abs/astro-ph/0507521)
- In 7 or more of 10 quads, X-ray flux ratios show strong microlensing; optical anomalies are smaller than X-ray ones by a factor ~2 — [Pooley et al. 2007](https://arxiv.org/abs/astro-ph/0607655)
- Predicted scatter for PMN J1632-0033 with a compact source: 0.6 mag (central image), 0.5-0.6 mag (image B), 0.05-0.1 mag (image A). For a source 10 times the stellar Einstein radius: 0.3, 0.1 and 0.008 mag — [Dobler, Keeton & Wambsganss 2007](https://arxiv.org/abs/astro-ph/0507522)
- HST quads: flux ratios "depart significantly" from smooth models even with a 20% flux error, most strongly in the bluest band — [Shajib et al. 2019](https://arxiv.org/abs/1807.09278)

**Lensed supernovae**
- iPTF16geu: image magnifications of -3.88, -2.99, -2.19 and -2.40 mag after dust correction, where models predict similar brightnesses. The spread is 1.7 mag — [Dhawan et al. 2020](https://arxiv.org/abs/1907.06756)
- SN Zwicky: two of four images brighter than predicted by ~1.7 and ~0.9 mag — [Pierel et al. 2023](https://arxiv.org/abs/2211.03772)

**Dust**
- 37 differential extinctions in 23 lenses: median ΔE(B-V) = 0.04 mag (optically selected) and 0.06 (radio selected), patchy, no trend with impact parameter. Only 7 of 23 have none — [Falco et al. 1999](https://arxiv.org/abs/astro-ph/9901037)

**Less affected tracers**
- JWST mid-IR warm-dust flux ratios reach 3% precision and avoid stellar microlensing, leaving the sensitivity to dark haloes — [Nierenberg et al. 2024](https://arxiv.org/abs/2309.10101)

**Counter-image asymmetry**
- Trailing images of two-image lensed SNe are typically demagnified; in quads some trailing images can be brighter — [Suyu et al. 2024 review](https://arxiv.org/abs/2301.07729)
- Quasar-lens statistics commonly require a double's flux ratio to be >0.1, because more asymmetric doubles are hard to find — [Oguri & Marshall 2010](https://arxiv.org/abs/1001.2037)

### Inferences
- **[ESTIMATE]** Singular isothermal sphere, source at b = β/θ_E: µ± = 1/b ± 1, flux ratio (1-b)/(1+b). Fraction of all doubly imaged sources with a flux ratio below R:

| R | Unweighted (source area) | Weighted by total µ | Weighted by total µ^1.5 |
|---|---|---|---|
| 0.3 | 71% | 46% | 27% |
| 0.1 | 33% | 18% | 10% |
| 0.03 | 11% | 6% | 3% |
| 0.01 | 4% | 2% | 1% |

  So a missing second image is common at shallow depth (R ~ 0.1) and rare in deep data (R ~ 0.01). The saddle has |µ| < 0.1 for 17% of the source area.
- **[ESTIMATE]** Sensible 1σ scatter in log-flux for a "would it be detected" test, in magnitudes: optical quasar minimum 0.3, saddle 0.7 with a faint tail; radio, narrow-line or mid-IR 0.1-0.2; extended galaxy 0.1-0.3. Add dust of ~0.1-0.2 mag in blue bands.
- Microlensing and small subhaloes change flux far more than position. A predicted bright image that is *absent* needs the anomaly to exceed the margin above the limit: if the prediction is 10 times the limit, only SDSS J0924-like cases fail.

### Gaps
- No published fraction of images suppressed by more than a given factor across a complete sample was extracted; the values above are individual systems or simulations.

## 4. Hidden under lens light, blends, field of view, spectroscopic incompleteness

### Takeaway
Cluster modellers routinely accept missing images for three documented reasons: too faint, contaminated by a galaxy, or outside the footprint. If a predicted image is bright and isolated but absent, they distrust the *data identification* first.

### Cited Findings
- The clearest published rule, from 12 MUSE clusters. Missing counter-images are accepted if (a) magnification is much lower, (b) there is strong contamination by a cluster member or foreground source, or (c) it falls outside the MUSE field. "Conversely, when the counterimage is predicted to be bright and isolated, but is not seen", the low-confidence source is removed from the catalogue — [Richard et al. 2021](https://arxiv.org/abs/2009.09784)
- The same work found up to 5-10 extra images per cluster as faint lines only by looking at model-predicted positions — [Richard et al. 2021](https://arxiv.org/abs/2009.09784)
- Abell 370: the published table lists images "predicted by the model, but no suitable counterimage is seen", which are not used as constraints; image 16.2 is predicted to lie behind a bright cluster galaxy. Only 4 of 22 systems were completely inside the first MUSE field — [Lagattuta et al. 2017](https://arxiv.org/abs/1611.01513), [2019](https://arxiv.org/abs/1904.02158)
- SDSS J1004+4112's fifth image has a peak brightness about equal to the BCG core and appeared only after subtracting the galaxy — [Inada et al. 2005](https://arxiv.org/abs/astro-ph/0503310)
- Fold pairs: Oguri & Marshall use the third-brightest image to define quad detectability, since the brightest two may be too close to deblend — [Oguri & Marshall 2010](https://arxiv.org/abs/1001.2037)
- SDSS lens selection is nearly complete only for separations ≥1 arcsec and flux ratios above 10^-0.5 (0.32) — [Oguri et al. 2006](https://arxiv.org/abs/astro-ph/0605571)
- SN Zwicky (θ_E = 0.168 arcsec) is resolved into four in HST optical filters but **unresolved in F160W** — [Pierel et al. 2023](https://arxiv.org/abs/2211.03772)
- Merging pairs such as A370 5.3/5.4 appear as a single line in MUSE spectra — [Lagattuta et al. 2017](https://arxiv.org/abs/1611.01513)
- Free-form models of SDSS J1004+4112 often "unfold" one observed image into **three predicted images very close to its true position**, with similar magnifications and delays, because the critical curve passes near it. The authors ignore these extras — [Perera et al. 2023b](https://arxiv.org/abs/2310.19884)
- MG 2016+112 contains a pair of merging *partial* images: only part of the source crosses the caustic — [More et al. 2009](https://arxiv.org/abs/0810.5341)

### Inferences
- **[ESTIMATE]** Merge two predicted images into one flux-weighted image when their separation is below about one PSF FWHM: ~0.08-0.1 arcsec HST optical, ~0.15 HST near-IR, ~0.03-0.06 JWST short wavelength, ~0.6-0.8 ground or MUSE, the beam for radio. Raise the threshold for unequal pairs. This has no citation; it should be a user setting.
- Within ~1 position error of a fold, a model may flip between 0 and 2 images. That flip is a discontinuity in the predicted count but a tiny physical change; any count penalty should be softened there.
- A strict one-to-one match would penalise the "unfolding" case above. Allowing several predicted images within the match tolerance of one observed image, merged by flux, avoids it.
- A detection mask (footprint and bright-galaxy regions) handles the hidden-image cases better than a global number.

### Gaps
- No published overall fraction of predicted cluster images that are missing was found. The papers list individual cases or explain them in text.

## 5. Images that have not arrived or have already faded

### Takeaway
For supernovae the number of images depends on date. Delays run from hours (small-θ_E galaxy lenses) to decades (clusters), so predicted images need an arrival-time check before they count as missing. For quasars delay does not hide images, but it mixes with variability to change flux ratios.

### Cited Findings
| System | Delay facts | Source |
|---|---|---|
| SN Refsdal | S1-S4 seen in late 2014 within ~30 days of each other (e.g. S4 at 24±7 d; flux ratio 0.34). SX arrived 376.0 (+5.6/-5.5) days after S1 at 0.30 (+0.05/-0.03) of its flux, ~8 arcsec away | [Rodney et al. 2016](https://arxiv.org/abs/1512.05734); [Kelly et al. 2023](https://arxiv.org/abs/2305.06377) |
| SN Refsdal, SY | Earlier image predicted to have appeared in 1994-2004, too faint for archival images | [Treu et al. 2016](https://arxiv.org/abs/1510.05750) |
| SN H0pe | Three images; delays -116.6 (+10.8/-9.3) and -48.6 (+3.6/-4.0) days relative to the last; µ = 4.3, 7.6, 6.4 | [Pierel et al. 2024a](https://arxiv.org/abs/2403.18954) |
| SN Requiem | Three images seen in 2016, gone by 2019. Fourth predicted for 2037±2 with µ = 0.4±0.2; fifth 2042±4, probably undetectable | [Rodney et al. 2021](https://arxiv.org/abs/2106.08935) |
| SN Encore | Same host as Requiem; predicted to have five images, only three detected so far (third at ~5σ after host subtraction). 1b-1a delay -39.8 (+3.9/-3.3) d; fourth image expected around 2030 | [Pierel et al. 2024b](https://arxiv.org/abs/2404.02139); [Pierel et al. 2025](https://arxiv.org/abs/2509.12301) |
| iPTF16geu | -0.23±0.99, -1.43±0.74, 1.36±1.07 d: all images visible together | [Dhawan et al. 2020](https://arxiv.org/abs/1907.06756) |
| SN Zwicky | predicted delays ≲1 day | [Pierel et al. 2023](https://arxiv.org/abs/2211.03772) |
| SDSS J1004+4112 (quasar) | D-C delay 2458.47±1.02 d (6.73 yr), the longest measured; microlensing changes flux by up to ~0.5 mag | [Muñoz et al. 2022](https://arxiv.org/abs/2206.08597) |

- Teams compare models by asking which images each predicts; for Encore, two images (1c and 1e) are missing from some posterior samples — [Suyu et al. 2025](https://arxiv.org/abs/2509.12319)
- Delay prediction error is ~10%, so a trailing image can appear days from the forecast — [Suyu et al. 2024 review](https://arxiv.org/abs/2301.07729)
- Shajib et al. adopt 20% flux error per image to cover intrinsic quasar variability — [Shajib et al. 2019](https://arxiv.org/abs/1807.09278)

### Inferences
- Rule for a transient: with explosion time t0 (or the phase of a reference image) known, image i has phase (t_obs - t_i)/(1+z_s). Predicted flux = µ_i × template flux(phase). Not arrived gives zero flux; faded gives flux below the limit. Neither should be penalised.
- The host galaxy's images are not time dependent. A missing SN image at a place where the *host* is multiply imaged is strong support for the delay explanation (Refsdal SX and Requiem image 4 were both predicted this way).
- This cause needs model delays, which need an assumed cosmology; a ±10-20% tolerance on delay is reasonable **[ESTIMATE]**.

### Gaps
- Final measured SX position offset relative to blind predictions was not extracted.

## 6. Clusters: missing counter-images, wrong identifications and their effect

### Takeaway
Misidentified systems are infrequent in the best-studied clusters, but one wrong image can create a spurious mass clump and double the rms. A likelihood needs protection against wrong *observed* images as well as against missing ones.

### Cited Findings
**Abell 2744, the best-documented case**
- Image 3.3, used by all modellers, was wrong: the corrected model places it 8 arcsec south. Cause: similar colours plus lens models built on the error. Previous models could not find counter-images 8.3, 14.3 and 18.3, or missed by >2 arcsec; after the fix all are found and reproduced to better than 0.3 arcsec — [Jauzac et al. 2015](https://arxiv.org/abs/1409.8663)
- Correcting the image changed the earlier model's rms from 1.26 to 0.84 arcsec, and the third large-scale mass clump that had been added to absorb the error was no longer needed (0.79 arcsec without it) — [Jauzac et al. 2015](https://arxiv.org/abs/1409.8663)
- With MUSE redshifts, two mis-configured systems (5 and 47, rms 3.24 and 1.71 arcsec) pushed the global rms to 1.87 arcsec. Removing them gave 0.77; the final model has 0.67. Six images (3.3, 8.3, 14.3, 36.3, 37.3, 38.3) were in dispute between earlier studies, out of 188 images in 60 systems — [Mahler et al. 2018](https://arxiv.org/abs/1702.06962)

**Other clusters**
- MACS J1149: teams vote on each system as gold, silver or rejected; some published systems were rejected. Baseline models use gold only — [Treu et al. 2016](https://arxiv.org/abs/1510.05750)
- MACS J0416 with JWST: 415 candidate images in 150 systems, of which 303 in 111 systems are "gold". The authors compared with another team's catalogue (42 candidate systems matched or inspected): 9 systems and 6 further images that team considered reliable were left out of gold, some for being undetected, very faint or behind a galaxy. They were *not proven wrong*. Teams sometimes chose different objects for the same image or positions ≳0.3 arcsec apart. Search radius for counter-images was ~15 arcsec, to avoid model bias — [Rihtaršič et al. 2025](https://arxiv.org/abs/2406.10332)
- Abell 370: wider spectroscopy moved image 3.3 to a different nearby galaxy, and changed the redshift of one of 22 systems — [Lagattuta et al. 2019](https://arxiv.org/abs/1904.02158)
- SDSS J1004+4112: a model run without potentially misidentified images largely removes the spurious extra images seen in the full-data model — [Perera et al. 2023b](https://arxiv.org/abs/2310.19884)
- Abell 1689 spectroscopy also rejected incorrect candidates (Limousin et al. 2007, cited in [Mahler et al. 2018](https://arxiv.org/abs/1702.06962))

**Predictive power**
- Simulated cluster Ares: rms stops improving beyond ~15-25 systems. At least 10 spectroscopic redshifts are needed to tell candidates apart by predicted position (rms <1 arcsec). The rms quoted in papers understates the error for *new* images. The test did not inject false identifications — [Johnson & Sharon 2016](https://arxiv.org/abs/1608.08713)
- Leaving a system out and predicting it (jackknife) tests this directly; a low rms alone does not show accuracy — [Nishida et al. 2025](https://arxiv.org/abs/2505.00553)

**How existing codes treat missing or extra images**
- Lenstool paper: for an observed *single* image predicted to be multiple, add χ² = Σ_k (x_obs - x_k)²/σ² over the n_k predicted images **above the detection limit, defined as 3× sky noise**. Cases with nonzero penalty "have to be flagged and investigated", as they mean either model failure or a missed image — [Jullo et al. 2007](https://arxiv.org/abs/0706.0048)
- SN Winny: reject any sample that predicts an unobserved image with |µ_macro| > 0.1. Injection tests showed |µ| ≈ 0.4 gives only ~1σ, so 0.1 has a factor ~4 margin for micro- and millilensing. Results did not change for thresholds from 0.1 to 1.5 — [Ecker et al. 2026](https://arxiv.org/abs/2602.16620)
- SGAS clusters: confirmed singly imaged galaxies are used to rule out models that predict counter-images for them — [Sharon et al. 2020](https://arxiv.org/abs/1904.05940)

### Inferences
- **[ESTIMATE]** Prior probability that an observed image or system is wrongly assigned: ~1-3% for spectroscopic systems; ~10% for colour-only candidates (basis: 2 of 60 systems mis-configured and 6 of 188 images disputed in A2744; 1 of 22 systems with a reassigned image in A370; 9 systems left out of gold against 42 candidates compared in MACS J0416, an upper bound that mostly reflects faintness). These could set the outlier fraction in a mixture likelihood.
- Signs of a wrong identification rather than a wrong model: one system carries most of the χ²; removing it drops the rms sharply (1.87 to 0.77 in A2744); its best-fit redshift moves away from the photometric value; it demands an extra mass clump with no visible galaxies.
- An unbounded Gaussian χ² with σ ~0.5 arcsec gives an 8 arcsec error χ² ≈ 256, which can outweigh all other images. This is the quantitative case for a capped or mixture term.
- Extra predicted images can mean faint, *not yet found* images as well as failures; penalties should never be silent (see Jullo et al.).

### Gaps
- No paper found gives a population-wide misidentification rate, or a controlled test injecting false systems. Acebron et al. 2017 ([Ares/Hera systematics](https://arxiv.org/abs/1704.05380)) and Meneghetti et al. 2017 ([comparison project](https://arxiv.org/abs/1606.04548)) supplied teams with correct image lists, so they do not measure this.

## 7. Realistic position errors and match tolerance

### Takeaway
Galaxy-scale image positions are measured to ~1-5 mas but smooth models are only good to ~10 mas. Cluster positions are measured to ~0.05 arcsec, but models are only good to 0.3-1 arcsec. The match tolerance must follow the model error, not the measurement error.

### Cited Findings
**Galaxy scale**
- HST quads: relative positions quoted to ~1 mas (statistical plus systematic) — [Shajib et al. 2019](https://arxiv.org/abs/1807.09278). SN Winny (adaptive optics): 1-14 mas — [Ecker et al. 2026](https://arxiv.org/abs/2602.16620). PS J0630 (Keck AO): 5 mas floor imposed — [Ostrovski et al. 2018](https://arxiv.org/abs/1709.08975)
- Dark substructure shifts images: simulated residuals peak at ≳10 mas after refitting — [Chen et al. 2007](https://arxiv.org/abs/astro-ph/0606359)

**Cluster scale: rms between model and data**

| Cluster / study | rms (arcsec) | Assumed σ (arcsec) |
|---|---|---|
| MACS J0416, [Grillo et al. 2015](https://arxiv.org/abs/1407.7866) | 0.36 (median 0.31) | - |
| MACS J0416, [Rihtaršič et al. 2025](https://arxiv.org/abs/2406.10332) | 0.52 | - |
| MACS J1149, seven models, [Treu et al. 2016](https://arxiv.org/abs/1510.05750) | 0.16 to 1.3 | 0.065 in [Grillo et al. 2016](https://arxiv.org/abs/1511.04093) |
| A2744, [Bergamini et al. 2023](https://arxiv.org/abs/2207.09416) | 0.37 | rescaled until χ² ≈ dof |
| MACS J1206, [Caminha et al. 2017](https://arxiv.org/abs/1707.00690) | first simple model 2.04 | 0.5 (HST), 1.0 (MUSE only) |
| 12 clusters, [Richard et al. 2021](https://arxiv.org/abs/2009.09784) | 0.5-0.9 typical | 0.5 |
| MACS J0138, one baseline model, [Suyu et al. 2025](https://arxiv.org/abs/2509.12319) | 0.36 | ×1.5 boost |
| SDSS J1004, [Oguri 2010](https://arxiv.org/abs/1005.3103) | - | quasars 0.04, galaxies 0.4 |

- Ignoring line-of-sight galaxies alone gives ~0.3 arcsec rms; HST measurement error is ~0.05 arcsec — [Chirivì et al. 2018](https://arxiv.org/abs/1706.07815)
- Standard practice is to boost position errors until χ² ≈ degrees of freedom, otherwise parameter errors come out too small — [Suyu et al. 2025](https://arxiv.org/abs/2509.12319)

### Inferences
- Use σ_tot² = σ_meas² + σ_model². **[ESTIMATE]** defaults: σ_model = 5-10 mas (galaxy), 50-100 mas (group), 0.3-0.5 arcsec (cluster, parametric).
- Match gate **[ESTIMATE]**: accept a match within ~5 σ_tot, i.e. ~0.05 arcsec (galaxy) and ~2-3 arcsec (cluster). The A370 authors allowed up to 10 arcsec and found no true counterpart beyond 3 arcsec ([Lagattuta et al. 2019](https://arxiv.org/abs/1904.02158)).
- For early search phases the tolerance should start much wider and shrink; otherwise "missing" images are only badly placed ones.
- Errors grow along the critical curve direction with magnification, so an isotropic σ is optimistic for highly magnified images; source-plane or magnification-weighted errors avoid this.

### Gaps
- The numerical thresholds in [Birrer & Treu 2019](https://arxiv.org/abs/1904.10965) (astrometric requirement for H0) were not extracted.

## 8. What limit counts as "would have been detected"?

### Takeaway
A magnification limit means nothing without the source flux. The usable quantity is a **flux ratio limit relative to the brightest observed image**, R = F_lim / F_max, because the unknown source flux cancels: an image is detectable if |µ_i| / |µ_max| > R. Convert to magnification only through the model's own µ_max.

### Cited Findings
**Limits actually reached**

| Data | Limit reached (flux ratio unless stated) | Source |
|---|---|---|
| Ground imaging of a lensed quasar, by injection | 1% of image B (G ≈ 24.0) | [Lemon et al. 2023](https://arxiv.org/abs/2206.07714) |
| HST quasar, 0.2 arcsec from a bright BCG | detected at 0.3-0.4% | [Inada et al. 2005](https://arxiv.org/abs/astro-ph/0503310) |
| Survey selection of doubles | 10% | [Oguri & Marshall 2010](https://arxiv.org/abs/1001.2037) |
| SDSS selection | 32% | [Oguri et al. 2006](https://arxiv.org/abs/astro-ph/0605571) |
| Radio, CLASS typical | 50-100 µJy/beam | [Quinn et al. 2016](https://arxiv.org/abs/1604.00173) |
| Radio, B1030+074 deep | 0.013% (10^-3.9) | [Quinn et al. 2016](https://arxiv.org/abs/1604.00173) |
| ALMA, SDP.81 | 0.08% of *total* flux | [Tamura et al. 2015](https://arxiv.org/abs/1503.07605) |
| Cluster, JWST search | 28.5 mag in F200W | [Rihtaršič et al. 2025](https://arxiv.org/abs/2406.10332) |

- Lenstool's published convention is a flux limit: 3× sky noise in the detection aperture — [Jullo et al. 2007](https://arxiv.org/abs/0706.0048)
- A pure |µ| > 0.1 cut has been used, but calibrated by injection for that source and image set — [Ecker et al. 2026](https://arxiv.org/abs/2602.16620)
- For cluster images, predicted and observed F814W magnitudes are compared in a figure with a ±0.3 mag band; how many images fall inside it was not checked here — [Jauzac et al. 2015](https://arxiv.org/abs/1409.8663)

### Inferences
**Suggested defaults [ESTIMATE], to be overridden by the user's own depth**

| Case | R = F_lim/F_max | Equivalent µ_lim if µ_max = 10 |
|---|---|---|
| Lensed quasar, HST, clear of the lens | 0.01 | 0.1 |
| Lensed quasar, HST, within ~0.3 arcsec of the lens centre | 0.05-0.1, or mask | 0.5-1 |
| Lensed quasar, ground based | 0.03-0.1 | 0.3-1 |
| Radio lens, survey depth (100 mJy source, 0.1 mJy noise, 3-5σ) | 0.003-0.005 | 0.03-0.05 |
| Radio lens, dedicated deep data | 1e-4 to 1e-3 | 0.001-0.01 |
| Cluster arc or galaxy | no universal value: use 10^(-0.4 (m_lim - m_brightest)) | e.g. brightest 25, limit 27.5: R = 0.1, µ_lim = 1 |
| Cluster-lensed SN | flux(phase) × µ against m_lim | - |

- Why clusters differ: many cluster constraints are themselves near the detection limit, so R can be 0.1-0.5 and missing counter-images are *normal*. In quasar and radio lenses the brightest image is usually far above the limit, so a missing image is informative.
- The usual "ignore |µ| < 0.1" shortcut equals R = 0.01 at µ_max = 10. It is about right for HST quasars, too strict on models of faint cluster sources (it would punish undetectable images), and too lenient for deep radio data.
- F_max is itself perturbed by microlensing. Safer: estimate the source flux from *all* matched images, e.g. the median of F_i/|µ_i|, then predict each unseen image's flux.
- Soft version **[ESTIMATE]**: P_det = Φ[(m_lim - m_pred)/s] with s ≈ 0.3-0.7 mag (section 3). Contribution of an unmatched predicted image to the log-likelihood: ln(1 - P_det + ε), with ε ~0.01-0.03 for unknown causes. This is zero for faint images and at most ln ε ≈ -3.5 to -4.6 per image, about the strength of a 2.6-3σ outlier. Multiply P_det by the mask (footprint, bright galaxies) and by the arrival-time factor (section 5).
- Extended sources: surface brightness is conserved, so a demagnified image is *smaller*, not dimmer per pixel. Whole-image flux limits are right for unresolved images; for arcs a surface brightness limit plus area is more accurate. Pixel-level fitting handles this automatically, so no count penalty is needed there.

### Gaps
- No paper found that sets a general default flux ratio limit by data type. The table is judgement anchored on the limits above and should be labelled so in any documentation.
- HST contrast curves against separation from the lens galaxy were not found.

## 9. Evidence checklist: is the image hidden, or is the model wrong?

### Takeaway
Ask these in order; only if all fail is the extra predicted image real evidence against the model.

### Cited Findings
- The checks combine published practice: magnification, contamination and field of view ([Richard et al. 2021](https://arxiv.org/abs/2009.09784)), flux above 3× noise ([Jullo et al. 2007](https://arxiv.org/abs/0706.0048)), a safety factor for microlensing ([Ecker et al. 2026](https://arxiv.org/abs/2602.16620)), and arrival time ([Rodney et al. 2021](https://arxiv.org/abs/2106.08935)).

### Inferences
1. Is it a maximum near the lens centre with a flux below the limit? Ignore it.
2. Is its predicted flux (scatter included) below the limit? Ignore it.
3. Is it on a bright galaxy, off the footprint, or in a gap? Ignore it, or down-weight it.
4. Is it within a PSF of another predicted image? Merge the pair.
5. For a transient: has it arrived, and not faded, at the epoch observed? If not, ignore it.
6. Is it present in only some posterior samples, or tied to one member galaxy's mass? Weak evidence; let the soft penalty act on that galaxy.
7. Otherwise (bright, isolated, in the field, on time) it is evidence against the model, *or* a new image to look for, *or* a wrong identification. Penalise it and report it.

An *observed* image with no predicted partner is different. None of the causes in sections 1-5 can explain it, because nature cannot hide a prediction that was never made. The explanations are a wrong model, a wrong identification, or missing small-scale mass (satellite, split near a member). It deserves the stronger but still bounded penalty.

### Gaps
- No study was found that measures how often each check succeeds on a common sample.
