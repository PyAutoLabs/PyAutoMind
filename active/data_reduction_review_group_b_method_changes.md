# Astra review group B: star-test method changes that need the human's ruling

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
Witness: each of findings 5, 6 and 9 is ruled by the human, and the ruled change ships with a test; until then no maturity row is promoted on star-test evidence.
Review-minutes: 15
Unattended: ready
Lane: any
Epic: data-reduction
Filed: 2026-12-13
Issued: 2026-12-13
Issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/113

From the independent Astra review of data-reduction phases 0-4 (2026-12-13). Groups A and C
shipped in PyAutoReduce#112 and autoreduce_workspace#15
(`complete/2026/12/data-reduction-review-fixes.md`). These three change what the bar-1
numbers mean, so they wait for the human. Review and triage:
`Science/scratch/data_reduction_astra_review_p0_p4/` (astra_review.md, TRIAGE.md).

- **5. The T7 native/drizzled ratio depends on sampling.** It uses fixed 7x7 stamps on both
  grids, with R = sqrt(sum resid^2)/flux, so at half the native scale a ratio near 0.5 can
  appear with no real improvement. Proposed: keep the historical T7 for equal-scale project
  controls; for general reductions, compare matched angular apertures with pixel-area
  normalisation, or decline to interpret unequal-scale ratios.
- **6. The aliasing summary compares different star sets.** Exposure and drizzle sides are
  pooled independently. Proposed: headline on the intersection of stars fitted on both sides,
  exposures aggregated per star first; keep the pooled number for project reproduction.
- **9. The maturity validator cannot enforce D1-strict.** A `passed` bar needs only a URL.
  Proposed: require structured reproduction evidence for `passed` (workspace script, library
  revision, result reference) and check that the decision page agrees with the verdict. The
  human still decides.

## Rulings (the human, 2026-12-13, each as proposed)

- 5: matched apertures. Keep the historical T7 number for equal-scale project controls; the
  pipeline's headline ratio compares residuals over the same angular aperture, normalised by
  pixel area.
- 6: common stars. The headline is computed on the stars fitted on both sides, with exposures
  aggregated per star first; the pooled number stays alongside for project reproduction.
- 9: structured evidence. A `passed` bar requires a `reproduction:` block (workspace script,
  PyAutoReduce revision, result reference), and the validator checks that the decision page
  states the same verdict. The human still decides.
