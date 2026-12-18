- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1877
## Summary
Laplace `moments` projection now handles prior transforms correctly in both directions. Inner variables with a transformed prior (Uniform, LogUniform, LogGaussian) are integrated in base space with the right Jacobian, so the log evidence matches quadrature when a truncated prior sends the factor down the quadrature path. The outer variable's Jacobian, which was counted twice, is counted once; this also fixes the LogGaussian scatter drift (log sigma 3.28 → 1.82 against the closed form's 1.83). Human ruling at launch: fix both bugs in one PR.

## Changed
- PyAutoFit (PyAutoLabs/PyAutoFit#1877): `moments.py` runs the inner Laplace step (mode, curvature, Gauss-Hermite points) in base space and maps points back for `project`; the outer `+log|dx/du|` term is removed; step narrowing (`MAX_STEP_FRACTION`, new public constant) applies only to transformed variables; the polish may take up to 20 steps from a non-concave point.
- autofit_workspace_test (PyAutoLabs/autofit_workspace_test#125): `scripts/graphical/analytic_gaussian_priors.py` comes off `no_run.yaml`.

## Verification
- Witness 1 held: `test_laplace_evidence[TruncatedGaussianPrior-moments]` passes with its xfail removed; the new inner-variable test matches quadrature to 0.15 in log evidence for U(0,10), U(0,20), LogUniform and LogGaussian.
- Witness 2 held (`ep_moments_loggaussian_transformed_scatter`): `analytic_gaussian_priors.py` gives `PARITY: PASS (48/48)` (main: FAIL 43/48); the log-space moment test matches `scipy.quad` to 1e-6.
- Independent Opus adversary review, 2026-12-18: CLEAN. Control run with main's `moments.py`: the conformance case and all 9 new tests fail. `test_autofit/graphical` + `messages`: 566 passed, 1 xfailed.
- CI green on both PRs. Merged by the human's /prm, 2026-12-18, after PyAutoFit#1875.

## Follow-up
- Not checked by the reviewer: the PR's 18-case stress sweep and unchanged-cost claim; that #1861 alone accounts for the prior-factor half.
- Scope beyond the plan, accepted at merge: the polish climbs from non-concave points (up to 20 steps, was 5).

## Original prompt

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
