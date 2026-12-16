# Reproduce the F160W exposure star numbers from a workspace script

Type: feature
Target: autoreduce_workspace
Repos:
- autoreduce_workspace
- PyAutoReduce
Themes:
- reduce
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: a workspace script run against PyAutoReduce main gives a median core residual within 0.1 points of 0.82% of peak on the ten confirmed F160W point sources, and the maturity row for `hst_wfc3_ir_F160W_exposures` reads passed with a `reproduction:` block naming that script.
Review-minutes: 10
Unattended: ready
Lane: wsl-data
Epic: data-reduction
Phase: 6
Filed: 2026-12-16

Remainder of `complete/2026/12/data-reduction-p6c-exposures.md`. The human accepted the star numbers for bar 1 on
2026-12-16 (exposures pass, mosaic does not). The record's own rule wants a workspace script and a run from main before a
bar reads passed, so the row still says "in research".

Report the two worse stars rather than dropping them: 3.5% (slacs0252) and 4.6% (the slacs0946 G = 18.9 star, central pixel
low, cause not known). Needs the cached SLACS F160W exposures and network access for Gaia.

Issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/147
