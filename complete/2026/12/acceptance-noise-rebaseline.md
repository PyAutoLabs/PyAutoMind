## acceptance-noise-rebaseline
- issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/89
- completed: 2026-12-06
- library-pr: https://github.com/PyAutoLabs/PyAutoReduce/pull/90

- Re-baselined the SLACS acceptance parity in `docs/design/hst_acs_pipeline.md` on deduplicated inputs (slacs0946/1430/0252, 4 unique direct-family exposures each): data within 0.4% of legacy after sky subtraction; noise `ivm_times_r` 1.31–1.33, R-free 0.96–0.97, `empirical` 1.02–1.05.
- Legacy-noise stance: legacy SLACS maps are R-free; accepted product is `"empirical"`; existing `noise_calibration="ivm"` is the R-free compatibility mode (no new mode).
- Decision taken: keep the direct exposure family over HAP (HAP SVM WCS off by 0.21–0.31 px relative within a visit; direct <= 0.09 px). `prototypes/hap_vs_direct_wcs.py` added.
- Human action: regenerate `Science/dataset/PJ011646` (WFC3/IR, carries R x IVM noise with R = 2.39) with `"empirical"` and re-check the `complete/PJ011646_final` fits.
- Open: the slacs0008 residual flux deficit (0.959 after dedupe) is still unexplained; slacs0008 was not re-reduced.
- Pending: RAL wave-1 science-invariance verdict.
- Gate: tests 328 passed / 3 skip; smoke n/a; review (independent Opus) FINDINGS→fixed→CLEAN; Heart STALE structural; witness held. Merged by human /prm, unchanged.

## Original prompt

# Re-baseline the slacs0008 acceptance parity after the HAP-dedupe fix

Type: research
Target: pyautoreduce
Repos:
- PyAutoReduce
Themes:
- reduce
Difficulty: small
Autonomy: safe
Priority: normal
Status: formalised
Consequence: glance
Witness: The parity-appendix table in `hst_acs_pipeline.md` carries re-measured data/noise ratios for 2-3 SLACS systems reduced with the deduplicated acquire stage, the legacy-noise stance (R-free or not) is stated with its evidence, the list of pre-2026-07-09 datasets needing regeneration is written, and the direct-vs-HAP family choice is recorded with WCS diagnostics.
Review-minutes: 3
Unattended: ready
Issued: 2026-12-06
Verified: 2026-12-06 ceb8eb93 (PyAutoReduce)
Lane: any
Filed: 2026-07-09 (backfilled from git)

Filed from the frame-products validation session (issue #16 / PR #18,
2026-07-09), which found the MAST acquire stage had been ingesting HAP
visit-level FLC copies (every exposure drizzled twice → IVM weights doubled
→ noise underestimated by √2) plus one failed 0-second exposure. Both fixed
on the frame-products branch; the acceptance-era parity numbers (issue #2:
data 0.941 / noise 0.925) were measured on the buggy mosaics.

Re-measured post-fix (recorded in the hst_acs_pipeline.md parity-appendix
addendum): data ratio 0.959, noise ratio 1.309, and the corrected map is
internally consistent (blank-sky map/empirical = 1.45 vs applied R = 1.36).
The flipped inference: legacy SLACS noise maps sit at our *uncorrected* IVM
noise level — they do not appear to carry the Casertano correlated-noise
correction, contrary to the spike-era conclusion drawn from √2-suppressed
maps.

Task: formally re-baseline the acceptance comparison —

1. Re-run the parity study on 2-3 SLACS systems with the corrected acquire
   stage (dedupe + usability screen), updating the parity-appendix table
   from its duplicated-input numbers.
2. Settle the legacy-noise stance: if legacy maps are R-free, decide and
   document whether our ~30%-higher chi²-faithful noise maps are the
   accepted product (lens-model error bars shrink relative to legacy fits)
   or whether an R-free compatibility mode is worth exposing.
3. Check whether any downstream modeling dataset already reduced with the
   duplicated-input pipeline needs regenerating (any target reduced before
   2026-07-09; cached targets carry duplicates until evicted).
4. Settle direct-vs-HAP family preference: PR #18 keeps the direct cal
   family (consistent with the align stage's a-priori-WCS design); the
   slacs1430 session's bug prompt suggested preferring the Gaia-aligned HAP
   copies instead (bug/pyautoreduce/acquire_duplicate_exposure_families.md,
   now resolved) — decide with WCS-diagnostic evidence.
