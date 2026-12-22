# The fixed 1e-8 jitter makes log det H wrong for the Adapt classes at tiny coefficients

Type: bug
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
Witness: log det H of every Adapt-family class matches the jitter-free 60-digit value to 0.01 across the default prior, or a prior limit is recommended with the evidence change tabulated.
Review-minutes: 8
Unattended: ready
Lane: any
Filed: 2026-12-22
Source: PyAutoLabs/PyAutoArray#769 (scripts: Science/scratch/adapt_evidence_failures/)

## What

At very small coefficients the smoothing links are comparable to the fixed `1e-8` added to the diagonal, so `log det H` is set by the jitter: wrong by 15 to 194 in the six cases checked. It is on `main` too. Options: a jitter relative to `H`, or a higher lower limit on the coefficient prior.
