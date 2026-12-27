- completed: 2026-12-26
- library-pr: https://github.com/PyAutoLabs/PyAutoArray/pull/792
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/667
- pending-release: PyAutoArray@https://github.com/PyAutoLabs/PyAutoArray/pull/792

Merged on 2026-12-26 on the human's `/prm`. The human chose to remove the jitter for new fits (question 1 of PyAutoMind#667), then asked for checks that it would not hurt existing fits, because `AdaptSplit` is the default.

- **What changed:** the six Adapt classes have a `jitter` argument, `None` by default, which adds nothing to H. `jitter=1.0e-8` gives the old matrices. The 1e-8 is kept if a coefficient is exactly zero, because H would be singular.
- **Witness met:** `log det H` of all six classes is within 0.01 of exact arithmetic at 1e-6, 0.01 and 1, on NumPy and JAX.
- **Data in electrons per second: no change to results.** On slacs1430+4105 a `source_pix[2]`-style Nautilus search gave a log evidence of 26553.90, against 26553.93 before. On the COSMOS-Web ring (400-pixel mesh, 6 seeds each) the means were 14453.9 and 14454.2, with the same scatter.
- **Bright flux units: the jitter did harm.** With source values of about 1e4 (images in counts) evidences were wrong by tens to over a hundred. At 1e5 they were thousands too low. Past `AdaptSplit` fits to such data are worth rerunning.
- **Fits get a new identifier,** so rerunning a script starts them again. Do not update PyAutoArray under a running SLaM chain.
- **Rejected:** with more mesh pixels than the data constrain, `Adapt` and `AdaptSplit` fits fail at coefficients of about 1e-4 and below. Searches reject these points and carry on.
- **Not changed:** `Constant` and `ConstantSplit` still add 1e-8. Filed on 2026-12-27 as `draft/bug/autoarray/constant_and_constantsplit_evidences_are_too_hig.md`.
- **Not tested:** interferometer data, and a full SLaM pipeline with the mass free.
- **Follow-up, not filed:** on the COSMOS-Web ring Nautilus with 75 live points reports convergence but lands on different parts of a narrow ridge, with a log evidence that varies by about 12 between seeds. It happens with and without the jitter.
- **Open half:** PyAutoLens#989 updates two pinned `AdaptSplit` values. Until it merges, `test__simulate_imaging_data_and_fit__linear_light_profiles_and_pixelization__delaunay_split` fails on PyAutoLens `main`.

## Original prompt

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
