- completed: 2026-12-28
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1912
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/671 (follow-up)
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1912

Merged on the human's `/prm`.

- **What changed:** `LaplaceOptimiser` fits Gamma and Beta variables in log or logit space, then sums the density there on a lattice, so the projection has the mean and variance of the tilted distribution.
- **Why this option:** worst errors on 45 one-parameter densities are 3e-6 std in the mean and 5e-6 in the variance. The fit in log or logit space alone is off by 0.56 std and 84%, and Gauss-Hermite there by 0.20 std and 54%. Gauss-Hermite in the variable itself often finds no peak.
- **Existing fits:** `projection="moments"` with a Gamma scale changes: its variance was 4.5% too large in the case checked. Fits without Gamma or Beta variables are identical to the last bit.
- **Limits:** up to three coupled parameters, and with three the update often falls back to the mode and curvature, with a warning.
- **CI:** the first push showed that rounding could make a matrix singular and trigger that fallback; fixed before the merge.
- **Left:** `draft/bug/autofit/the_laplace_evidence_of_an_ep_factor.md`, found here: the Laplace evidence ignores the correlation of the parameters.

## Original prompt

# Laplace fits of EP factors on Gamma and Beta variables fail

Type: bug
Target: PyAutoFit
Repos:
- PyAutoFit
Themes:
- graphical-ep
Difficulty: medium
Autonomy: supervised
Priority: normal
Memory: wiki/methods/concepts/expectation-propagation.md
Status: formalised
Consequence: judge
Witness: `LaplaceOptimiser` fits a non-conjugate factor on a variable with a `GammaMessage` and one with a `BetaMessage`, and the mean and variance agree with numerical integration to the accuracy of a Laplace projection.
Review-minutes: 8
Unattended: ready
Lane: any
Issued: 2026-12-28
Filed: 2026-12-28

`PoissonCountFactor` and `BinomialFactor` have exact updates, but any other factor on the same variable cannot be fitted by `LaplaceOptimiser`:

- `GammaMessage`: `TypeError: __init__() got an unexpected keyword argument 'lower_limit'`. `MeanField.from_mode_covariance` passes the limits to `from_mode`, and `GammaMessage.from_mode` passes them on to `__init__`. `factor_step` does not catch a `TypeError`, so the EP run ends.
- `BetaMessage`: `AttributeError: 'NoneType' object has no attribute 'logpdf'`. It has no `from_mode` either.

Decide first what the projection should match. The Laplace path gives a mode and a curvature, and `GammaMessage.from_mode` uses them as a mean and a variance, which is poor for a skewed message. Fitting in log or logit space, or `LaplaceOptimiser(n_gauss_hermite=...)`, may be better.

Source: cloud Growth shift on EP of 2026-12-28 (PyAutoMind#671, PyAutoFit#1904).

<!-- formalised by the Intake (Conception) Agent on 2026-12-28 from file:/tmp/claude-0/s/199702507893/scratchpad/fu/a.md -->
