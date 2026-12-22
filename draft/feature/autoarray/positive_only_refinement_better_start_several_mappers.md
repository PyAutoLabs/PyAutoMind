# Speed up the exact positive-only solution for fits with several pixelized sources

Type: feature
Target: PyAutoArray
Repos:
- PyAutoArray
Themes:
- pixelization
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: with 2 x 324 source pixels the NumPy positive-only linear algebra at coefficients 1 and 30 takes less than twice the time of PyAutoArray before #770, with solutions unchanged to 1e-8 in the objective; the JAX time is measured too.
Review-minutes: 8
Unattended: ready
Lane: any
Filed: 2026-12-22
Source: PyAutoLabs/PyAutoArray#769 (scripts: Science/scratch/adapt_evidence_failures/)

## What

PyAutoLabs/PyAutoArray#770 refines the positive-only solution exactly. With one source this is cheap. With two 324-pixel sources the NumPy linear algebra takes 75 to 236 ms at ordinary coefficients, against about 20 ms before, because the active set needs many passes from its starting point. Ideas: start from the solver's full solution at ordinary coefficients instead of the scaled `H`, or skip the refinement where the rounding of `H` is negligible.
