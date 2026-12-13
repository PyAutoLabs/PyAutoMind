Data-reduction epic phase 4: star tests (bar 1), with PyAutoReduce#97 folded in on the human's ruling.

Wave 4a (PyAutoReduce#109): `autoreduce/psf/star_identity.py`, which provides a Gaia DR3 star-identity prior
(cached `gaia_dr3.ecsv`, quiet offline fallback), a locus anchored on the new adapter field
`expected_psf_fwhm_arcsec` with a >30% guard, up-the-ramp saturation from DQ (WFC3/IR,
NIRCam), ring-aware crowding, and `psf.star_selection` in `reduction.json`. F160W: all 7 Gaia
G17-20 stars are selected (before: 0); route A FWHM 0.26-0.31" → 0.19-0.20" (library
0.175-0.182"). The witness passes on 1430 and 0252; 0946 was accepted as an explained fail
(driz_cr thins its Gaia stars' cores). ACS slacs1430: 114 → 69 stars, 0.1285" → 0.1015".

Wave 4b (PyAutoReduce#110): `autoreduce/validation/star_tests.py` (aliasing, held-out
chi-squared, native/drizzled ratio, pixels per FWHM) and `star_validation.py`, with a pipeline
`_validate` stage writing `reduction.json["validation"]`. By default the mosaic side runs
(3-5 s); the exposure side is opt-in (`validate_exposures`). Pixels per FWHM is recorded both
drizzled and native. Control: with the projects' STScI PSFs, library code reproduces F160W
(0.82% exposures; 3.55-5.00% drizzles) and F814W T7 (0.64-0.68) exactly, and T6 within
0.7-3.4% (a noise-map fix landed after T6 ran).

Follow-ups filed: `draft/bug/autoreduce/frame_epsf_route_is_weak_on_acs_and_wfc3_ir.md`
(phase 6), `draft/research/autoreduce/recheck_slacs1430_f814w_psf_after_star_identity.md`.

- issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/108
- library-pr: https://github.com/PyAutoLabs/PyAutoReduce/pull/109
- library-pr: https://github.com/PyAutoLabs/PyAutoReduce/pull/110

## Original prompt

# Data reduction phase 4: star tests in PyAutoReduce (the bar-1 measurements)

Type: feature
Target: PyAutoReduce
Repos:
- PyAutoReduce
Themes:
- reduce
Difficulty: large
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: the star-test unit tests pass with no heavy stack; the integration run reproduces the projects' numbers (F160W 0.8% core RMS on exposures, 3.6-5.0% on the drizzle; F814W T7 ratio 0.64-0.72) within their scatter or explains the difference; `reduction.json` carries the new validation block.
Review-minutes: 30
Unattended: ready
Lane: wsl-data
Epic: data-reduction
Phase: 4
Filed: 2026-12-12
Issued: 2026-12-13
Issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/108

Phase 4 of the `data-reduction` epic (ledger:
`draft/feature/autoreduce/data_reduction_epic.md`). One repo: PyAutoReduce.

## Why

Bar 1 of the maturity record is "really good residuals on stars or other
objects" (the human, 2026-12-12). The epic's rule R5: bar 1 is measured by the
library's own star tests, so it is measured the same way for every instrument
and lands in every dataset's record.

Today nothing in PyAutoReduce refits the PSF to individual stars, although
the design promised "fit residuals go into reduction.json"
(`docs/design/hst_acs_pipeline.md:279`). `autoreduce/validation/parity.py`
has registration/parity statistics only. The star tests that produced the
epic's numbers exist only as science-project scripts:

- B (`Science/development/reduce_hst_f160w`): `scripts/star_aliasing_test.py`
  (295 lines; handoff F5).
- A (`Science/complete/reduce_hst_f814w`): `scripts/t6_psf_routes.py` (282
  lines, held-out-star chi-squared) and `scripts/t7_native_vs_drizzled.py`
  (164 lines).

The numbers they produced:

- F160W: 1.31 pixels per PSF FWHM. Star core RMS 0.8% of peak on the
  exposures against 3.6-5.0% on every drizzle from 0.065" to 0.13".
- F814W: held-out bright-star chi-squared for the focus-matched STDPBF
  library 5.02 / 13.61 / 8.12, legacy 10.8 / 18.2 / 17.8, STARRED 9.8 / 14.2
  / 39.9. T7: drizzled/native residual 0.64-0.72, so drizzling helps F814W
  stars. The 1430 PSF misfit (13.6) is present in single exposures too.

## Scope

- `autoreduce.validation` gains three tests, promoted from the project
  scripts and made instrument-general:
  - (a) Star aliasing test (B `scripts/star_aliasing_test.py`, handoff F5):
    fit isolated stars with the PSF at the exact sub-pixel position on the
    exposures and on the drizzle; report core residual as % of peak and
    reduced chi-squared for each.
  - (b) Held-out-star chi-squared for any PSF route (A
    `scripts/t6_psf_routes.py`).
  - (c) Native against drizzled residual ratio (A
    `scripts/t7_native_vs_drizzled.py`).
- Pixels per PSF FWHM as a recorded fact (1.65 ACS F814W, 1.31 WFC3/IR
  F160W, per B's handoff).
- Results are written into `reduction.json` under `psf` / a new `validation`
  block, with per-star rows, the stars used, and stamps saved for the report
  (phase 5).
- Unit tests on synthetic star fields (known PSF, known sub-pixel shifts)
  with known answers; an integration script on real data in `scripts/`.
- Control: reproduce the projects' numbers on the same data (F160W: 0.8% on
  exposures, 3.6-5.0% on the drizzle; F814W: T7 0.64-0.72) and record any
  difference with its cause.

## Out of scope

- New PSF routes (phase 6a) and the exposure-level product (phase 6c).
- The human-readable report (phase 5).
- Ruling any maturity row (phase 2 and the human).
- Any autolens, autogalaxy, autoarray or autofit import (rule R2).

## Dependencies

None inside the epic; independent of phases 0, 1, 1b, 2 and 3. Phases 5 and 6
need this phase. Rulings D1-D3 do not affect it.

## Evidence

- B `scripts/star_aliasing_test.py`, `results/report/aliasing_report.pdf`,
  `results/figures/aliasing_star_test.png`, `star_concentration.png`,
  `results/tables/aliasing/*.csv`, and `wiki/project/handoff_pyautoreduce.md`.
- A `scripts/t6_psf_routes.py`, `scripts/t7_native_vs_drizzled.py`,
  `results/tables/psf_routes/residual_stacks.png`.
- PyAutoReduce `docs/design/hst_acs_pipeline.md:279`,
  `autoreduce/validation/parity.py`.
