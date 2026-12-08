Merged 2026-12-08 as PyAutoReduce#96 (ec58eedbb) via human /prm; issue PyAutoReduce#95 closed.

What shipped: the HST noise map's source Poisson term is now `max(sci - S, 0) / t`, where S is the residual sky pedestal measured as the median of the blank-sky pixels `measure_background_scale` already selects; applied in both empirical and ivm modes. The shipped `data.fits` is unchanged.

Gates at PR-open: 62 passed (noise_calibration, noise, keck_combine_psf); targeted smoke none selected; independent Opus review CLEAN; witness full/bkg 1.0047/1.0066/1.0057 <= 1.01; Heart scoped STALE, RED under heart-ack.

Human decision at /prm (2026-12-08): the global blank-sky median sky accepted. No change made to the PR before merge.

## Original prompt

# Residual sky pedestal enters the HST noise map's source Poisson term

Type: bug
Target: PyAutoReduce
Repos:
- PyAutoReduce
Themes:
- reduce
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: glance
Witness: on the three SLACS reductions (noise_calibration="empirical"), blank-sky full noise map / sigma_5 is within 1% of the background term alone (0.990 today), i.e. the source term adds no more than 1% on blank sky
Review-minutes: 2
Unattended: ready
Verified: 2026-12-08 2e0cdfb3 (PyAutoReduce)
Lane: wsl-data

# Residual sky pedestal enters the HST noise map's source Poisson term

Drafted and filed through `/intake` by the Session 2 agent (Opus 5.5, reduce_hst_f814w),
2026-12-03, on James's instruction.

Type: bug
Target: pyautoreduce
Repos:
- PyAutoReduce
Themes:
- reduce
Difficulty: small
Priority: normal
Autonomy: supervised
Lane: wsl-data
Witness: on the three SLACS reductions (noise_calibration="empirical"), blank-sky full noise map / sigma_5 is within 1% of the background term alone (0.990 today), i.e. the source term adds no more than 1% on blank sky

## Defect

The HST noise map's source term is `max(sci, 0) / t` (`autoreduce/noise/rms.py`,
`noise_map_from`). The AstroDrizzle mosaics keep a residual sky pedestal after
`skymethod="globalmin+match"`, so on blank sky the source term counts sky photons (whose
noise is already in the weight-map term) as source Poisson noise, and also picks up the
positive half of the background noise. Related to finding A3 (per-pixel effective exposure)
but separate: this is about which counts belong in the source term at all.

## Evidence (Session 2, PyAutoReduce#85, merged in #86; record `complete/2026/12/noise-empirical-calibration.md`)

Blank sky of the full mosaic, library mask, 27,600 to 29,400 blocks of 20 x 20 px:

| | slacs0946+1006 | slacs1430+4105 | slacs0252+0039 |
|---|---|---|---|
| blank-sky median sci (e-/s) | 0.0068 | 0.0093 | 0.0024 |
| background term k/sqrt(W) / sigma_5 | 0.990 | 0.990 | 0.990 |
| full map / sigma_5 | 1.003 | 1.021 | 1.000 |

The excess orders with the pedestal. Session 1 measured the local sky beyond 5.75" at
+0.0136 / +0.0174 / +0.0040 e-/s (legacy +0.0069 / +0.0079 / +0.0019). Tables:
`results/tables/t5_noise_modes.json`, page `wiki/project/2026-12-03-session2-noise-calibration.md`
in the science project.

## Fix (to be planned in /start_dev)

Options to weigh: subtract a local / 2D sky estimate before forming the source term (as the
lens model would see it); or floor the source term at a sky-noise threshold; or fix the
pedestal upstream in the sky stage. Record the choice and the blank-sky sky level in
`reduction.json`.

<!-- formalised by the Intake (Conception) Agent on 2026-12-03 from file:/home/jammy/Science/Science/development/reduce_hst_f814w/wiki/project/drafts/bug_sky_pedestal_in_poisson_term.md -->
