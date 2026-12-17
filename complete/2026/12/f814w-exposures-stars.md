# f814w-exposures-stars

- shipped: 2026-12-17
- completed: 2026-12-17
- issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/151
- library-pr: https://github.com/PyAutoLabs/PyAutoReduce/pull/152
- workspace-pr: https://github.com/PyAutoLabs/autoreduce_workspace/pull/33
- epic: data-reduction

The human ruled F814W exposures "in research" on the stars bar (2026-12-17), on the evidence of autoreduce_workspace#32: 0.83% of peak
on the exposures, 2.68% on the mosaic, 18 bright stars. Lensing stays unresearched. The decision page
`docs/maturity/hst_acs_F814W_exposures.md` says what would move each bar. No independent review.

## Original prompt

# F814W exposures: stars bar to "in research"

Type: docs
Target: PyAutoReduce
Repos:
- PyAutoReduce
- autoreduce_workspace
Themes:
- reduce
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: the maturity record, its decision page and the workspace status lines all say F814W exposures are in research on stars, and both repos' CI passes.
Review-minutes: 3
Lane: wsl-data
Epic: data-reduction

Issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/151

The human ruled "In research" for stars on 2026-12-17, on the evidence of autoreduce_workspace#32. Lensing stays unresearched.
PyAutoReduce merges first; the workspace status lines are generated from its record.
