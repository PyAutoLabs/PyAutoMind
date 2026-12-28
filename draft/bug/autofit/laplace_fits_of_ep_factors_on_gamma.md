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
Blocked-by: PyAutoFit#1904
Filed: 2026-12-28

`PoissonCountFactor` and `BinomialFactor` have exact updates, but any other factor on the same variable cannot be fitted by `LaplaceOptimiser`:

- `GammaMessage`: `TypeError: __init__() got an unexpected keyword argument 'lower_limit'`. `MeanField.from_mode_covariance` passes the limits to `from_mode`, and `GammaMessage.from_mode` passes them on to `__init__`. `factor_step` does not catch a `TypeError`, so the EP run ends.
- `BetaMessage`: `AttributeError: 'NoneType' object has no attribute 'logpdf'`. It has no `from_mode` either.

Decide first what the projection should match. The Laplace path gives a mode and a curvature, and `GammaMessage.from_mode` uses them as a mean and a variance, which is poor for a skewed message. Fitting in log or logit space, or `LaplaceOptimiser(n_gauss_hermite=...)`, may be better.

Source: cloud Growth shift on EP of 2026-12-28 (PyAutoMind#671, PyAutoFit#1904).

<!-- formalised by the Intake (Conception) Agent on 2026-12-28 from file:/tmp/claude-0/s/199702507893/scratchpad/fu/a.md -->
