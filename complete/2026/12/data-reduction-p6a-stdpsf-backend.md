Slice 6a of data-reduction phase 6: the STScI library PSF as `psf_backend="stdpsf"`.

Anderson's STDPSF grids (and the focus-diverse STDPBF for ACS, focus fitted per exposure on the
build-half stars) evaluated at the target in each exposure, rendered into blank copies and drizzled
with the science run's settings. Library files are cached with checksums; offline with no copy is a
clear stop. Human ruling 2026-12-13: stdpsf is the default for ACS/WFC, WFC3/IR and WFC3/UVIS
(decision page `docs/maturity/psf_default_hst.md`); route A stays available, JWST/Keck unchanged.

Witness: the F160W kernel equals the project's; F814W held-out bright-half chi2 5.22 / 14.01 / 7.97
against the project's 5.05 / 14.07 / 8.14; in the pipeline it beats route A on every star test
(exposure core RMS 0.6-1.2% against 25-40%). 558 tests pass. The workspace fix caught a KeyError
the new default would have caused in the ACS start_here / step_by_step scripts.

Open: Gaia was down during the witness and the real download was only HEAD-checked; rerun filed as
`draft/research/autoreduce/rerun_p6a_witness_gaia_online_real_download.md`. UVIS included by ruling,
not witnessed. Per-frame products still use the field-star PSF.

- issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/117
- library-pr: https://github.com/PyAutoLabs/PyAutoReduce/pull/118
- workspace-pr: https://github.com/PyAutoLabs/autoreduce_workspace/pull/17

## Original prompt

# Data reduction phase 6a: the STScI library PSF as a psf_backend

Type: feature
Target: PyAutoReduce
Repos:
- PyAutoReduce
- autoreduce_workspace
Themes:
- reduce
- psf
Difficulty: large
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: on the projects' data, the phase-4 star tests score library 6a at least as well as the project scripts (F814W held-out bright-half chi2 5.02 / 13.61 / 8.12; F160W exposure core RMS 0.82%, drizzled FWHM 0.175-0.184"), shown beside route A.
Review-minutes: 25
Lane: wsl-data
Epic: data-reduction
Phase: 6a
Filed: 2026-12-13
Issued: 2026-12-13
Issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/117

Slice 6a of phase 6 (`draft/feature/autoreduce/data_reduction_p6_promote_routes.md`), filed
when the human approved its plan on 2026-12-13.

## Plan (approved)

- `autoreduce/psf/stdpsf.py`: a `psf_backend="stdpsf"` that loads Anderson's STDPSF (WFC3/IR,
  WFC3/UVIS, ACS) or focus-diverse STDPBF (ACS) grid, evaluates it at the target on each chip of
  each exposure (ACS: focus level fitted per exposure on the build-half stars, blended between
  levels), renders it into blank exposure copies and drizzles them with the science run's exact
  pixfrac, scale and kernel (CR steps off). Writes pixel-centred `psf.fits` / `psf_full.fits` and a
  `psf` record (library file + checksum, focus per exposure, grid point).
- Library files downloaded once from STScI into the cache with checksums recorded; offline with
  no cached copy is a clear stop, never a silent fallback. Existing project copies can be pointed at.
- `psf/fallback.py`'s stub wired to the same code. JWST and Keck unchanged.
- The default per instrument is not changed here: the witness measures it and the human rules.
- The backend exposes its native per-exposure PSF so the opt-in exposure-side star tests can
  score against it (narrows `draft/bug/autoreduce/frame_epsf_route_is_weak_on_acs_and_wfc3_ir.md`).
- Synthetic tests; R2 imports test. Workspace: a short `psf_backend="stdpsf"` example in the HST
  dials guide.

## Evidence

A `Science/complete/reduce_hst_f814w/scripts/stdpbf_focus.py`, `stdpbf_pert.py`;
B `Science/development/reduce_hst_f160w/scripts/stdpsf_drizzled.py`; library copies under
`~/Code/PyAutoLabs/scratch/reduce_hst_f160w/stdpsf_lib`.
