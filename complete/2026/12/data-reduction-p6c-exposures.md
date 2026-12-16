# data-reduction-p6c-exposures

- shipped: 2026-12-16
- issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/138
- library-pr: https://github.com/PyAutoLabs/PyAutoReduce/pull/142
- epic: data-reduction phase 6c

HST frame products ship the STScI library PSF at the target, per chip, plus a copy at 4x sampling. WFC3/IR frames keep pixels
flagged only as an IR blob or hot, as the drizzle does. Manifest version 5. On the 12 SLACS F160W exposures this matches
the reduce_hst_f160w project's set: data to 4e-6 e-/s after the 0.4 to 1.3% sky difference, noise exactly, 4x PSF to 3e-5 of peak.

Ten confirmed point sources have a median core residual of 0.82%; two are at 3.5% and 4.6%. The second is the slacs0946 G = 18.9
star whose central pixel reads low, cause not known. The human accepted the numbers on 2026-12-16. 704 tests.

Remainder: the maturity row needs a workspace script run from main before it can read passed, filed as
`draft/feature/autoreduce/f160w_exposure_star_numbers_from_a_workspace_script.md`.

## Original prompt

# WFC3/IR exposure-level product with the library PSF (data-reduction 6c)

Type: feature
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
Witness: the library's WFC3/IR frame products for the three SLACS F160W lenses reproduce the project's exposure pack (data, noise, sky, mask, 4x PSF), and the exposure star tests score the shipped frame PSF at about 0.8% core RMS on confirmed point sources
Review-minutes: 20
Unattended: ready
Lane: wsl-data
Epic: data-reduction
Phase: 6c
Filed: 2026-12-16

> do everything left in phase 6 autonomously

(The human, 2026-12-16, Claude Code desktop; slices of `data_reduction_p6_promote_routes.md`.)

**Plan** (stacked on 6e)
1. Frame `psf.fits` / `psf_full.fits` come from the STScI library PSF at the target when `psf_backend="stdpsf"` (the HST default), plus `psf_oversampled.fits`, the same model at 4x sampling. This replaces the weak frame ePSF (about 105% core residual on F160W), which stays for `psf_backend="epsf"`.
2. WFC3/IR frames accept DQ bits 512 and 16, as the science drizzle does. ACS and UVIS keep the strict policy.
3. The manifest records the PSF route, the position it was evaluated at and the DQ policy.
4. Check against the project's `flt_imaging.py` pack, rerun the exposure star tests, identify the odd 0946 source, and give the human the numbers for the F160W bar-1 ruling. The ruling itself stays with the human.

Also answers the filed bug "the frame ePSF route is weak on ACS and WFC3/IR exposures".
