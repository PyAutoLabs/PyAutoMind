- completed: 2026-12-30
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1917
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/675
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1917

Cloud Growth shift of 2026-12-29. Merged on the human's command in chat ("Merge last night prs").

- **What changed:** The Laplace evidence of an EP factor uses the whole covariance.

## Original prompt

# The Laplace evidence of an EP factor ignores correlations

Type: bug
Target: PyAutoFit
Repos:
- PyAutoFit
Difficulty: medium
Autonomy: supervised
Priority: normal
Memory: wiki/methods/concepts/expectation-propagation.md
Status: formalised
Consequence: judge
Witness: for the factor above, `log_evidence` of an EP run with `LaplaceOptimiser` equals the exact value to 1e-6 at s = 2, 0.5 and 0.1 (it is off by 0.02, 0.51 and 1.96 on `main`), and the means and widths of one update are identical to `main`.
Review-minutes: 9
Unattended: ready
Lane: any

# The Laplace evidence of an EP factor ignores correlations

`EPMeanField.log_evidence` is too high after a fit with `LaplaceOptimiser` if a factor correlates its parameters. The means and widths are right.

`MeanField.from_mode_covariance` (`autofit/graphical/mean_field.py`) sets `log_norm = fun - projection(mode).log_value`. `projection` is the product of the marginals, so this is the integral of a Gaussian with their widths and no correlation. The Laplace integral needs the determinant of the whole covariance. The result is too high by `-0.5 * log det(R)`, where `R` is the correlation matrix of the parameters at the mode.

## Evidence

Measured on `main` at `bfd6a347e` with one factor `N(1 | a + b, s)` and priors `N(0, 1)` on `a` and `b`, where Laplace should be exact:

| s | correlation | exact log Z | Laplace log Z | excess | -0.5 log(1 - r^2) |
|---|---|---|---|---|---|
| 2.0 | -0.20 | -1.898 | -1.878 | 0.020 | 0.020 |
| 0.5 | -0.80 | -1.547 | -1.036 | 0.511 | 0.511 |
| 0.1 | -0.99 | -1.517 | 0.447 | 1.963 | 1.963 |
| 0.02 | -0.9996 | -1.516 | 2.050 | 3.566 | 3.566 |

A whole `EPOptimiser` run gives the same excess in `log_evidence` for the first three.

It matters where models are compared by the evidence: the better a factor constrains a combination of its parameters, the more it is favoured.

## What to do

- Take `log_norm` from the determinant of the whole Hessian at the mode. `from_mode_covariance` is given only its blocks, so the caller (`autofit/graphical/laplace/optimiser.py`) has to pass the determinant or the evidence. Parameters that are fixed, deterministic variables and transformed or truncated messages need a check of their own.
- Fits that take their evidence from a quadrature (`projection="moments"`, `n_gauss_hermite`, and the lattice for Gamma and Beta variables of PyAutoFit#1912) or from a sampler do not use this value, unless they fall back to it.
- `log_evidence` changes for existing Laplace fits. EP can stop on `evidence_tol`, so the number of sweeps, and with it the last digits of the means and widths, can change too. Say so in the PR.
- Update section 5 of `autofit/graphical/README.md`.

Witness: for the factor above, `log_evidence` of an EP run with `LaplaceOptimiser` equals the exact value to 1e-6 at s = 2, 0.5 and 0.1 (it is off by 0.02, 0.51 and 1.96 on `main`), and the means and widths of one update are identical to `main`.

Source: found while working on PyAutoFit#1912, 2026-12-28.

<!-- formalised by the Intake (Conception) Agent on 2026-12-28 from evidence.md -->
