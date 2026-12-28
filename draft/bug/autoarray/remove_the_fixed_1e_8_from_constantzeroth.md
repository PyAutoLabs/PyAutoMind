# Remove the fixed 1e-8 from ConstantZeroth

Type: bug
Target: PyAutoArray
Repos:
- PyAutoArray
Themes:
- regularization
- evidence
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: with a zeroth coefficient of 1e-6, the ConstantZeroth evidence of one pixelized source agrees with high-precision arithmetic to 1e-6 on NumPy and JAX (it is 4.6 too high now); a zeroth coefficient of exactly 0 still gives a finite evidence; an MGE regularized by ConstantZeroth has the same solution as before for source values of order 1.
Review-minutes: 5
Unattended: ready
Lane: any

`ConstantZeroth` always adds `1e-8` to the diagonal of its regularization matrix (`constant_zeroth.py`, and again in `regularization_row_sums_from`). The zeroth term already makes the matrix positive definite, so the `1e-8` only distorts the evidence if the zeroth coefficient squared is comparable to it.

- For source values of order 1 the evidence is 4.6 too high at a zeroth coefficient of 1e-6, and right at 1e-2 and above.
- For source values of about 7e4 (data in counts) the best evidence is 15 too low and the best coefficients are wrong.

## Decision

The human said yes on 28 December 2026 (question 2 of PyAutoMind#670), with a condition: **test its use with an MGE.** Their concern is that the small value is there mainly so that the Gaussians of an MGE get acceptable solutions, and that a bad solution would not show up in the evidence. They expect that an MGE does not need it.

## Do

- Add the value only if the zeroth coefficient is exactly zero, with a `jitter=None` argument, as PyAutoArray#792 did for the other `Zeroth` classes. Adding the argument makes finished `ConstantZeroth` fits start again when rerun: say so on the PR.
- Test MGEs: a `Basis` regularized by `ConstantZeroth`, with and without a pixelized source, positive-only and free solver, NumPy and JAX. **Compare the intensities of the Gaussians and the chi-squared, not only the evidence.**

## A first check of the MGE

One simulated lens, 30 Gaussians regularized by `ConstantZeroth` (neighbour coefficient 1), pixelized source, positive-only solver, NumPy, one noise seed:

| Zeroth coefficient | Chi-squared with the 1e-8 | without it | Evidence with | without |
|---|---|---|---|---|
| 1e-2 | 2191.7517 | 2191.7517 | 3510.651 | 3510.651 |
| 1e-4 | 2191.7433 | 2191.7433 | 3506.458 | 3506.111 |
| 1e-6 | 2191.7433 | 2191.7433 | 3506.111 | 3501.506 |
| 0 | 2191.7433 | fails, `LinAlgError` | 3506.111 | - |

So the solution did not need it unless the zeroth coefficient is exactly zero. The intensities themselves were not compared.

An MGE **without** a regularization does not use this value. It uses `no_regularization_add_to_curvature_diag_value`, which has its own prompt: `draft/bug/autoarray/mge_fits_are_wrong_for_data_in.md`.

Source: the research report in the first comment of PyAutoMind#670.

<!-- formalised by the Intake (Conception) Agent on 2026-12-28 from file:/tmp/claude-0/s/430080212897/scratchpad/file/constant_zeroth_jitter.md -->
