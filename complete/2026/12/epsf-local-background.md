Merged 2026-12-08 as PyAutoReduce#99 (d836c3d94) via human /prm; issue PyAutoReduce#98 closed.

What shipped (`autoreduce/psf/epsf.py`): each ePSF star stamp has the 3σ-clipped median of an annulus outside the extended kernel subtracted before the build (stamps with <50 usable annulus pixels dropped; `reduction.json` `psf.local_background` records annulus and level), and the PSF FWHM is now fitted rather than grid-snapped.

Gates at PR-open: tests 129 passed, 3 skipped; witness on b02330e (ring/peak -5.9e-5, EE(0.5") 0.933 vs legacy 0.948, fwhm 1.854); review FINDINGS → fixed → CLEAN; Heart YELLOW under heart-ack.

Human decision at /prm (2026-12-08): the stellar size cut / ring-median method accepted as shipped. No change made to the PR before merge.

## Original prompt

# Subtract a local background from ePSF star stamps; fix the PSF diagnostics

Type: bug
Target: PyAutoReduce
Repos:
- PyAutoReduce
Themes:
- reduce
Difficulty: small
Autonomy: supervised
Priority: high (blocks every route a / b psf comparison)
Status: formalised
Consequence: glance
Witness: on slacs0946+1006 the route A psf_full.fits outer-ring median is below 1e-5 of its peak and EE(0.5") is within 0.05 of the legacy PSF's
Review-minutes: 2
Unattended: ready
Verified: 2026-12-08 2e0cdfb3 (PyAutoReduce)
Lane: wsl-data

# Subtract a local background from ePSF star stamps; fix the PSF diagnostics

Drafted by a Session 1 agent (reduce_hst_f814w, 2026-12-03); filed through `/intake` by the
Session 2 agent (Opus 5.5) on James's instruction, 2026-12-03.

Type: bug
Target: pyautoreduce
Repos:
- PyAutoReduce
Themes:
- reduce
Difficulty: small
Priority: high (blocks every route A / B PSF comparison)
Autonomy: supervised
Lane: wsl-data
Witness: on slacs0946+1006 the route A psf_full.fits outer-ring median is below 1e-5 of its peak and EE(0.5") is within 0.05 of the legacy PSF's

## Defect

Route A (photutils ePSF on the mosaic, the default) builds the PSF from star stamps that still
carry the mosaic's sky pedestal. Nothing subtracts a local background before `extract_stars`:
`autoreduce/psf/epsf.py:68` passes the raw mosaic (`extract_stars(NDData(sci), positions,
size=size)`), and `autoreduce/psf/stars.py:82` subtracts the global sigma-clipped median only
for detection, not for the stamps. The pedestal goes into the ePSF, and `normalise_kernel`
(`epsf.py:23-37`) then divides by a sum that is mostly pedestal.

Second part, same area: `_fwhm_of` (`epsf.py:110-117`) returns twice the largest pixel radius
above half maximum, so it snaps to the pixel grid, and `reduction.json` records it as
`psf.fwhm_pix`.

## Evidence (measured on real data, Session 1)

slacs0946+1006, PyAutoReduce main 442813e, defaults + `proposal_ids=("10886",)`, 131 stars
after the selection cuts, `n_stars_used` 87:

- `psf_full.fits` (61 x 61): peak 0.0197. The median of its outer ring is 1.52e-4 per pixel,
  which times 61^2 is 0.57: about 57 % of the unit sum is a flat pedestal.
- Encircled energy at 0.5" (exact aperture at the fitted centre): 0.358 for `psf_full.fits`,
  against 0.948 for the legacy `psf_full.fits`. At 0.1": 0.108 against 0.635.
- `psf.fits` (21 x 21, renormalised crop): elliptical Moffat FWHM 0.109", beta 1.16,
  EE(0.1") 0.27 against legacy 0.0754", beta 1.45, EE(0.1") 0.66.
- The new mosaic's local sky beyond 5.75" of the lens is +0.0136 e-/s
  (`globalmin+match` leaves a residual pedestal), the same order as the stamp pedestal needed
  to produce the ring level above.
- `reduction.json` `psf.fwhm_pix` = 2.0 exactly; the project's Moffat fit gives 2.18 px.

Tables: `results/tables/psf_metrics.json`; script: `scripts/psf_metrics.py`.

## Star / galaxy purity (added 2026-12-03, Session 2)

Route A accepted 87 to 119 "stars" per field (`n_stars_used` 87, 119, 89). That is more than a
high-latitude ACS/WFC field should hold, so many are probably compact galaxies. Check star /
galaxy separation (e.g. size, concentration, a Gaia cross-match) before any route A PSF is
trusted; a galaxy-contaminated stack also broadens the core, independent of the pedestal.

## Fix (to be planned in /start_dev)

1. Subtract a local background per star stamp before the ePSF build (sigma-clipped annulus,
   e.g. 25 to 35 px), or subtract a 2D background from the star-pass image.
2. Replace `_fwhm_of` with a fitted FWHM (Moffat or Gaussian) and record ellipticity.
3. Give `psf.fits` / `psf_full.fits` a header (method, pixel scale, oversampling, n stars).

## Witness

On slacs0946+1006 the route A `psf_full.fits` outer-ring median is below 1e-5 of its peak and
EE(0.5") is within 0.05 of the legacy PSF's; `reduction.json` FWHM is not an integer or
half-integer.

<!-- formalised by the Intake (Conception) Agent on 2026-12-03 from file:/home/jammy/Science/Science/development/reduce_hst_f814w/wiki/project/drafts/bug_epsf_star_stamp_background.md -->
