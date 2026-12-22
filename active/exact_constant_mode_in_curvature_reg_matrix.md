# Handle the constant mode of F+H exactly, so large regularization coefficients give the right evidence

Type: bug
Target: PyAutoArray
Repos:
- PyAutoArray
- autolens_workspace_test
Themes:
- pixelization
Epic: regularization-evidence-precision
Phase: 1
Difficulty: large
Autonomy: supervised
Priority: high
Status: formalised
Issued: 2026-12-22
Consequence: judge
Witness: on the 4,800 map points of PyAutoArray#766 the library log evidence is finite and within 1 of the reference for all eight Adapt-family classes, AdaptSplitZerothPower included, in NumPy and under jax.jit; the JAX gradient is finite and matches finite differences; evidences at ordinary coefficients are unchanged to 1e-8 relative.
Review-minutes: 15
Unattended: ready
Lane: any
Filed: 2026-12-22
Source: PyAutoLabs/PyAutoArray#766 (evidence and scripts: Science/scratch/adapt_evidence_failures/)

## Original request (verbatim, all phases)

> I think we do option b, we make sure that fixes AdaptSplitZerothPower, we ensure this is ok in JAX, then sort Matern and then ask if the *Power classes should be the default hereaffter (e.g. flexiblity improves models)

## What

`H` grows with the coefficient until float64 rounding in it exceeds the data's constraint on the constant mode of `F+H`. Then `log det(F+H)`, `s^T H s` and chi-squared are wrong. Write the source as a constant plus differences from one pixel per block (determinant 1), so the large entries of `H` never meet the constant.

## Must cover

1. `Constant`, `ConstantSplit`, `Adapt`, `AdaptSplit` and their `*Power` versions.
2. `AdaptSplitZeroth` and `AdaptSplitZerothPower`, whose `log det H` is wrong too. Their smoothing part and diagonal part have to be kept apart, because subtracting them afterwards loses the precision.
3. NumPy and JAX, including `jax.vmap` and gradients.
4. The positive-only solver: take the unconstrained grounded solution when no pixel is negative, and otherwise solve as now. The determinant and `s^T H s` use the grounded form either way.
5. Inversions with linear light profiles, several mappers, edge-zeroed pixels, and joint inversions (`joint/group.py`).

## Also closes

`draft/bug/autoarray/interferometer_log_evidence_large_regularization_coefficient_cholesky.md` if its witness passes (check it explicitly).
