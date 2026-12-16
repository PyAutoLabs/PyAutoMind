# data-reduction-p6-promote-routes

- closed: 2026-12-16
- type: phase map, retired by the human ("Yes, retire both"); it shipped no PR of its own
- epic: data-reduction phase 6

All five slices shipped, each with its own record: `complete/2026/12/data-reduction-p6a-stdpsf-backend.md`,
`complete/2026/12/data-reduction-p6b-exposure-sky.md`, `complete/2026/12/data-reduction-p6c-exposures.md`,
`complete/2026/12/data-reduction-p6d-centring.md` and `complete/2026/12/data-reduction-p6e-align-cr.md`.

Outcome: the F160W exposures pass the stars bar (`complete/2026/12/f160w-exposure-stars.md`). Missed: drizzled F160W stars keep
2.3% (0.13") and 3.6% (0.065") core residuals against a 2% target, and recentring reaches 0.034" against 0.02".

Open elsewhere: Keck north-up resampling and CRVAL, in `draft/bug/autoreduce/pyautoreduce_keck_nirc2_mosaics_are_not_north.md`.

## Original prompt

# Data reduction phase 6: promote the validated reduction routes into PyAutoReduce (slice 6a-6e)

Type: feature
Target: PyAutoReduce
Repos:
- PyAutoReduce
Themes:
- reduce
Difficulty: too-large
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: per slice, the phase-4 star tests, run by the library on the projects' data, match or beat the project-script numbers (F160W exposures 0.8% core RMS; F814W held-out chi-squared 5.0 / 13.6 / 8.1).
Review-minutes: 30
Unattended: needs-slicing
Lane: wsl-data
Epic: data-reduction
Phase: 6
Filed: 2026-12-12

Phase 6 of the `data-reduction` epic (ledger:
`draft/feature/autoreduce/data_reduction_epic.md`). One repo: PyAutoReduce.
**Marked for slicing: slice at pick-up into 6a-6e, one PR each.** 6d is
already a separate prompt.

## Why

Without this phase no maturity bar can pass under ruling D1's recommended
strict rule (a bar passes only when code on PyAutoReduce main reproduces the
result): the results that got close to good star residuals came from project
scripts, not from the library.

Today STScI library PSFs (STDPSF / STDPBF) are not implemented; the HST
tier-2 PSF is a stub (`psf/fallback.py:21-31`); the default PSF is the
field-star ePSF on the mosaic. The projects found:

- F814W (A, `Science/complete/reduce_hst_f814w`): held-out bright-star
  chi-squared for the focus-matched STDPBF library 5.02 / 13.61 / 8.12,
  legacy 10.8 / 18.2 / 17.8, STARRED 9.8 / 14.2 / 39.9. Route A ePSF: 34-61%
  flat pedestal, excluded until fixed. No formal PSF default was made.
- F160W (B, `Science/development/reduce_hst_f160w`): the STDPSF library
  drizzled at the lens (FWHM 0.175-0.184") beats route A (0.26-0.31") by 4-7
  times in chi-squared on stars. Registration ~0.1 native pixel rms.
  `MDRIZSKY` holds 0.00-0.10 e-/s against a true sky of 0.44-0.54 e-/s.
  driz_cr clips 1-2 core pixels of bright stars. The exposure-level route
  (`scripts/flt_imaging.py`, registration fitted with the lens centre
  pinned) gives lens cores of 0.6-1.2% of peak, 1.7-3.0 sigma; star core RMS
  is 0.8% of peak on the exposures against 3.6-5.0% on every drizzle.

## Scope (one PR per slice)

- **6a. STScI library PSF as a `psf_backend`.** The STDPSF / STDPBF library
  evaluated at the target and drizzled with the science image's own dials
  (pixfrac and output scale must match), focus-matched for ACS (A
  `scripts/stdpbf_focus.py` 270 lines, `scripts/stdpbf_pert.py` 186 lines; B
  `scripts/stdpsf_drizzled.py` 270 lines; handoff F2). Decide the default per
  instrument from the phase-4 held-out-star test, and record it.
- **6b. Measure the sky per exposure** (handoff F4; `MDRIZSKY` is not the
  sky).
- **6c. Exposure-level product for WFC3/IR** (B `scripts/flt_imaging.py`,
  280 lines, handoff F3): per-exposure cutouts with their astrometry,
  measured sky, a 4x library ePSF at the target, surface-brightness units,
  with the loader's autolens import removed. Align with the frames manifest
  (joint-inversion 1c,
  `complete/2026/12/frames-manifest-jacobian.md`) and
  the FITS contract (phase 1b,
  `complete/2026/12/data-reduction-p1b-fits-contract.md`).
- **6d. Lens-centring check:** already filed as
  `complete/2026/12/data-reduction-p6d-centring.md`,
  adopted as a member (`Phase: 6d`). Work it from that prompt.
- **6e. Alignment refinement and IR cosmic-ray handling:** B3 (the TweakReg
  trigger is documented but not wired) and IR cosmic-ray handling that does
  not clip star cores (B4). Drafts for both exist in B's
  `wiki/project/drafts/`.

## Related, not members

- PyAutoReduce#97 (route A star selection on WFC3/IR): fixed by phase 4a
  (PyAutoReduce#109, Gaia prior and anchored locus); related to 6a.
- The detector-angle weight test for IR (handoff F6).

## Out of scope

- The star tests themselves (phase 4).
- Ruling maturity rows (phase 2 and the human).
- Lens-model fits inside PyAutoReduce (rule R2); bar-2 evidence lives
  downstream.

## Dependencies

Needs phase 4 (each slice's witness is the phase-4 star tests). 6c also
follows phase 1b and joint-inversion 1c. Phase 7 needs this phase. Ruling D1
decides whether results from this phase are what turns a bar to passed.

## Evidence

- A `scripts/stdpbf_focus.py`, `stdpbf_pert.py`, `t6_psf_routes.py`.
- B `scripts/stdpsf_drizzled.py`, `flt_imaging.py`,
  `star_registration_test.py` (107 lines), `results/figures/psf_0946.png`,
  `noise_blocks.png`, `wiki/project/handoff_pyautoreduce.md`.
- A `results/figures/t1_noise.png`, `t3_bits.png`.
- PyAutoReduce `psf/fallback.py:21-31`.
