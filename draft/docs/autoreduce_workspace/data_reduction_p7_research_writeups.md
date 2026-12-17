# Data reduction phase 7: the research write-ups for HST F814W and F160W, with concise downstream lensing scripts

Type: docs
Target: autoreduce_workspace
Repos:
- autoreduce_workspace
- autolens_workspace
- autogalaxy_workspace
Themes:
- reduce
Difficulty: large
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: a reader of `scripts/hst_acs/start_here.py` alone can say whether to drizzle F814W and why; a reader of `scripts/hst_wfc3_ir/start_here.py` alone can say why F160W needs the exposures; both scripts run end to end on library code; the smoke list has at least the offline sections enabled if ruling D2 is yes.
Review-minutes: 30
Unattended: ready
Lane: wsl-data
Epic: data-reduction
Phase: 7
Filed: 2026-12-12

Phase 7 of the `data-reduction` epic (ledger:
`draft/feature/autoreduce/data_reduction_epic.md`). autoreduce_workspace
first, then the downstream scripts in autolens_workspace and
autogalaxy_workspace.

Progress: slice 1 (F160W) shipped 2026-12-17, `complete/2026/12/f160w-write-up.md`. Left: 2 F814W, 3 the top-level map,
4 the downstream lensing scripts (own plan).

Since 2026-12-17 (autoreduce_workspace#30, `complete/2026/12/load-exposures-pixel-scales.md`)
`hst_acs/individual.py` recommends the mosaic for ACS, because the skewed pixels leave 0.12" of position
error when an exposure loads with two pixel scales. For slice 2: the closing list of
`hst_acs/start_here.py` still says to "model the undrizzled frames", which conflicts with that.

## Why

The human, 2026-12-12: research and the reasons for decisions belong in
`autoreduce_workspace`: "priortize research and explanations of why we do
things a certain way being the core purpose of start_here.py and anything
else just being API stuff." One resource per instrument where the human can
reduce, optimally, both a drizzled version and the individual exposures, see
the optimal PSF and other methods, "and visually see the limitations of the
mosaic". Lensing findings belong in autogalaxy_workspace and
autolens_workspace, as dedicated concise per-instrument scripts that link to
autoreduce_workspace (rule R1).

Today (autoreduce_workspace main 8e17282): no script states a verdict on
mosaic versus individual exposures for F814W (`hst_acs/individual.py:387-390`:
"Which to use is a modeling decision"). `hst_wfc3_ir` has only
`start_here.py` and `step_by_step.py`: no individual, psf, dials or simulator
script, and no statement that F160W needs individual exposures. No
star-residual or mosaic-limitation figure exists in any script. Every
`smoke_tests.txt` entry is commented out (archive network + heavy stacks); no
small reduced dataset is committed; `.gitignore:12-15` bans FITS.

The findings to write up (science projects A =
`Science/complete/reduce_hst_f814w`, B =
`Science/development/reduce_hst_f160w`):

- F814W: PyAutoReduce defaults (0.05", pixfrac 0.8, square, driz_cr, default
  bits) with `noise_calibration="empirical"` (k = 1.134 / 1.167 / 1.099;
  PyAutoReduce#86). Held-out bright-star chi-squared: focus-matched STDPBF
  5.02 / 13.61 / 8.12, legacy 10.8 / 18.2 / 17.8, STARRED 9.8 / 14.2 / 39.9.
  T7: drizzled/native residual 0.64-0.72, so drizzling helps F814W stars.
  Exposure-level modelling of F814W was never run. Lens evidence: 0946
  subhalo dlogZ 84.3 (empirical) / 81.1 (STDPBF), reseed scatter ~12;
  Einstein radius within 0.5%.
- F160W: 1.31 pixels per PSF FWHM. Star core RMS 0.8% of peak on the
  exposures against 3.6-5.0% on every drizzle from 0.065" to 0.13". STDPSF
  drizzled at the lens beats route A by 4-7 times in chi-squared on stars.
  The exposure-level route gives lens cores of 0.6-1.2% of peak, 1.7-3.0
  sigma.

## Scope

- Rewrite `scripts/hst_acs/start_here.py` (F814W) and
  `scripts/hst_wfc3_ir/start_here.py` (F160W) as the research write-up: what
  we recommend and why, the evidence with numbers, the alternatives that
  were tested and rejected, then the optimal reduction of both the mosaic
  and the individual exposures, the optimal PSF, and the phase-4 star
  figures that show what the mosaic loses. State pixels per FWHM and what it
  implies.
- API detail moves to `step_by_step.py`, `dials.py`, `psf.py`,
  `individual.py` (add the missing WFC3/IR ones).
- Follow the workspace's docstring and `__Contents__` conventions and Brain
  `skills/WRITING_STYLE.md`.
- Top-level `scripts/start_here.py` becomes the map: status table first
  (generated from the phase-2 maturity record).
- Unresearched instruments: scripts untouched apart from the generated
  status banner (rule R7).
- Downstream: one concise script per researched instrument under
  `autolens_workspace/scripts/imaging/data_preparation/` (and
  autogalaxy_workspace where it applies) that loads a PyAutoReduce dataset,
  states the lensing-side findings (bar-2 evidence: subhalo recovery,
  Einstein radius, core residuals, the lens-centring requirement), and links
  back. No reduction prose is duplicated there. Per-dataset precedent:
  `autolens_workspace/dataset/multi_galaxy/sdssj1011+0143/` (README.md,
  info.json, prep.py).
- D2 is ruled yes (2026-12-12): the committed star-stamp dataset and the smoke-test
  entries it enables.

## Out of scope

- New library features; the write-ups use library code as it stands after
  phases 1, 2, 5 and 6.
- Instruments other than ACS F814W and WFC3/IR F160W beyond their generated
  banners.
- Euclid.

## Dependencies

Needs phases 1 (separation), 2 (maturity record), 5 (per-dataset record) and
6 (promoted routes), and two rulings, both RULED 2026-12-12 as recommended
(epic ledger):

- D2: commit a small star-stamp evidence dataset per researched instrument
  (a few hundred KB), reversing the `.gitignore` FITS ban for that folder, so
  star-residual sections run offline and in smoke tests. Recommended: yes.
- D3: F814W individual exposures, written up as untested or researched
  first. The evidence does not show exposures are better for F814W (T7:
  drizzling helps stars, 0.64-0.72); B's project expects a gain in lens
  cores but nobody measured it. Recommended: write up as "mosaic validated
  on stars to the level stated; exposures untested", and open a Cortex
  research wave separately. Blocks the F814W text.

Phase 8 needs this phase.

## Evidence

- A: `scripts/t6_psf_routes.py`, `t7_native_vs_drizzled.py`,
  `results/tables/psf_routes/residual_stacks.png`,
  `results/figures/t1_noise.png`, `t3_bits.png`, wrap-up journal.
- B: `results/report/aliasing_report.pdf`,
  `results/figures/aliasing_star_test.png`, `star_concentration.png`,
  `psf_0946.png`, `noise_blocks.png`, `results/tables/aliasing/*.csv`,
  `wiki/project/handoff_pyautoreduce.md`.
- autoreduce_workspace `hst_acs/individual.py:387-390`, `.gitignore:12-15`,
  `smoke_tests.txt`.
