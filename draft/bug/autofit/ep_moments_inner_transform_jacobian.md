# Laplace moments leaves out the prior transform's Jacobian for inner variables

Type: bug
Target: PyAutoFit
Repos:
- PyAutoFit
- autofit_workspace_test
Themes:
- graphical-ep
Difficulty: small
Autonomy: supervised
Priority: high
Status: draft
Consequence: judge
Witness: `test_laplace_evidence[TruncatedGaussianPrior-moments]` in `test_ep_conformance.py` passes with its xfail marker removed, and a unit test with inner U(0, 20), LogUniform and LogGaussian priors matches quadrature to 0.15 in log evidence.
Review-minutes: 10
Unattended: ready
Verified: 2026-12-17 b329f639 (PyAutoFit), d4d7da29 (autofit_workspace_test)
Lane: any
Epic: graphical-ep
Filed: 2026-12-17
Parent: PyAutoFit#1868 (EP conformance suite)

## What happens

`LaplaceOptimiser(projection="moments")` integrates over a truncated parameter by quadrature and over the others ("inner" variables) by a conditional Laplace approximation. When an inner variable has a Uniform, LogUniform or LogGaussian prior, the log evidence is wrong. Two factors sharing a TruncatedGaussian prior, with unshared U(0, 10) parameters: -1.98, where the exact value is -4.69 and `mode` gives -4.75.

It happens only when a truncated (or scale) parameter puts the factor on the quadrature path. Otherwise `moments` runs the `mode` code and is right.

## Cause

The inner integral runs over the physical parameter, but a transformed message's `logpdf` is the density in base space at that point, without |dz/dx| (PyAutoFit#1498). Each factor's evidence is off by that Jacobian. Changing the unshared prior to U(0, 20) separates this from a missing prior normaliser: the error is 3.68, the Jacobian predicts 3.70 and a missing normaliser 4.15.

| Unshared prior | Error in log evidence, `moments` |
|---|---|
| U(0, 10) | +2.71 |
| U(0, 20) | +3.68 |
| LogUniform(0.1, 100) | +5.13 |
| LogGaussian(1, 0.5) | +2.97 |

The Jacobian varies with the parameter, so the projected mean can shift too; check it.

## Related

`ep_moments_loggaussian_transformed_scatter.md` is the same confusion on the outer variables, where the Jacobian is counted when it should not be. Fix the two together.

## Answers from the human
- 2026-12-17, at the launch of shift 2026-12-17-pm: fix both together. This task includes `draft/bug/autofit/ep_moments_loggaussian_transformed_scatter.md` (read its diagnosis and Witness); one PyAutoFit PR covers both bugs, and both Witnesses apply.
