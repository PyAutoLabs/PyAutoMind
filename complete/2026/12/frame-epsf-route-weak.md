# frame-epsf-route-weak

- closed: 2026-12-16
- type: superseded, NOT fixed; retired by the human ("Yes, retire both")
- epic: data-reduction phase 6

The per-frame ePSF route is still weak: about 105% of peak on WFC3/IR F160W exposures and 6 to 8% on ACS F814W. It no longer
matters by default. Since PyAutoReduce#142 the default HST frames ship the STScI library PSF, which gives 0.73% on F160W
exposure stars.

It still applies to `psf_backend="epsf"` and to `psf_from_frames=True` on HST. The likely cause, the DQ patch replacing
pixels in star cores, was never confirmed. Reopen this if a filter without an STScI library needs a frame PSF.

## Original prompt

# The frame ePSF route is weak on ACS and WFC3/IR exposures

Type: bug
Target: PyAutoReduce
Repos:
- PyAutoReduce
Themes:
- reduce
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: with the phase-4 star tests (`validate_exposures=True`), the frame ePSF's exposure core residual on the three SLACS F160W fields and the native residual on the three F814W fields come within a stated factor of the STScI library PSF's (0.82% and 1.1-1.8%), or the PR documents why the route cannot reach it and what replaces it.
Review-minutes: 20
Unattended: ready
Lane: wsl-data
Epic: data-reduction
Phase: 6
Filed: 2026-12-13

Found by data-reduction phase 4b's control (PyAutoReduce#108, 2026-12-13); filed under
phase 6 on the human's ruling.

**2026-12-16:** PyAutoReduce#142 ships the STScI library PSF on the default HST frames, so this now only affects
`psf_backend="epsf"` and `psf_from_frames=True`. The human may want to close it as documented instead.

## Defect (measured)

`autoreduce/psf/frame_epsf.py` (per-frame native ePSF; also feeds
`frame_combine.combined_mosaic_psf` / `psf_from_frames`), scored by the phase-4 star tests
on the same stars and data as the STScI library PSF:

- WFC3/IR F160W exposures: core RMS about 105% of peak, against 0.82% for STDPSF.
- ACS F814W native residual (T7 definition): 6-8%, against 1.1-1.8% for the focus-matched
  STDPBF. It drives the library-route T7 ratio down to 0.32-0.48 (project 0.64-0.68).

Likely cause, not yet proven: the DQ patch replaces flagged pixels with a local median in
the estimator's working image, and it hits star cores heavily (306k patched pixels on one
ACS chip). On undersampled WFC3/IR the few-star native ePSF may also be unusable.

## Scope

- Confirm the cause (patch fraction inside star cores; with and without the patch).
- Fix or replace the route; coordinate with phase 6a (STScI library PSF backend), which may
  supersede it as the exposure PSF.
- Until fixed, the exposure-side star tests mostly measure this route; they are opt-in
  (`validate_exposures`) for that reason and for cost.

## Evidence

Phase 4b control report (`scripts/star_tests_control.py` on the reduce_hst_f160w and
reduce_hst_f814w data); PR for wave 4b of PyAutoReduce#108.
