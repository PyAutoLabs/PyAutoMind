# F814W exposures research wave

Type: research
Target: PyAutoReduce
Repos:
- PyAutoReduce
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Epic: data-reduction
Consequence: judge
Witness: a Cortex project (or a new wave in an existing one) records the F814W exposure-level star test and lens-core comparison on the three SLACS lenses, and the maturity record row "ACS F814W exposures" carries a bar 1 status the human ruled from it.
Review-minutes: 9
Unattended: ready
Lane: ral

From ruling D3 of the `data-reduction` epic (2026-12-12). The human: "yes do ecommended … This will
act as a good example of us using the system we build in this task".

**Since 2026-12-17** (`complete/2026/12/f814w-write-up.md`): the star test on the three lenses is done. Bright stars: 0.83% of peak on
the exposures, 2.68% on the mosaic, 0.96% on the mosaic with the PSF drizzled at each star. T7 made its PSF at each star, which is why
it favoured drizzling. Left for this wave: the lens-core comparison, and any change to the maturity
row, which the human ruled "in research" on stars (2026-12-17).

Phase 7 writes F814W up as "mosaic validated on stars to the level stated; exposures untested". This
task is the separate research wave that tests the exposures, and it is meant as the worked example
of the system the epic builds: it goes up the research ladder (phase 3), measures bar 1 with the
library star tests (phase 4: star aliasing test, held-out-star chi-squared, native against drizzled
ratio, pixels per FWHM), writes its datasets with the per-dataset record (phase 5), and ends with a
human ruling on the maturity record row (phase 2).

What is known: drizzling helps F814W stars (T7: drizzled/native residual 0.64-0.72); ACS F814W has
1.65 pixels per PSF FWHM, against 1.31 for WFC3/IR F160W where exposures won; the 1430 PSF misfit
(13.6) is present in single exposures too. B's project expects a gain in lens cores, but nobody
measured it on F814W. Exposure-level lens fits need the `joint-inversion` epic.

Depends on phases 2, 3, 4 and 5 of `data-reduction`; lens-level work also on `joint-inversion`.
Do not start before those exist: the point is to use them.

Evidence: `Science/complete/reduce_hst_f814w` (T7, `scripts/t7_native_vs_drizzled.py`, wrap-up
journal 2026-12-12), `Science/development/reduce_hst_f160w` (`scripts/star_aliasing_test.py`,
`scripts/flt_imaging.py`, `results/report/aliasing_report.pdf`).

<!-- formalised by the Intake (Conception) Agent on 2026-12-12 from file:/tmp/claude-1000/-home-jammy-Code-PyAutoLabs/023a84ab-0df3-4ef6-8b1a-35839f47e92b/scratchpad/intake/d3.md -->
