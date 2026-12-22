## adapt-constant-mode
- issue: https://github.com/PyAutoLabs/PyAutoArray/issues/769
- completed: 2026-12-22
- library-pr: https://github.com/PyAutoLabs/PyAutoArray/pull/770, https://github.com/PyAutoLabs/PyAutoLens/pull/965
- pending-release: PyAutoArray@https://github.com/PyAutoLabs/PyAutoArray/pull/770
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/965
- summary:
  - Phase 1 of epic regularization-evidence-precision. The constant mode of `F+H` is now its own variable, so evidences stay right at large regularization coefficients (NumPy, JAX, positive-only solver, joint inversions).
  - With several mappers the difference between their levels is also its own variable, because two uniform sources give the same image.
  - `log det H` removes the most regularized pixel instead of the first. Three PyAutoLens pins changed for this reason, with the human's OK.
  - Three rounds of independent review found faults that the smooth test sources had hidden; random systems against 60-digit references are the better check (`phase1_random.py` in Science/scratch/adapt_evidence_failures/).
  - Known limits: slower NumPy positive-only fits with several sources; at extreme signal-to-noise (`1^T F 1` about 2e11) with small coefficients NumPy fits with two sources fail more often than before.
  - Follow-ups filed: draft/bug/autoarray/jit_pixel_signals_differ_from_numpy_delaunay.md, draft/bug/autoarray/adapt_fixed_jitter_wrong_at_tiny_coefficients.md, draft/feature/autoarray/positive_only_refinement_better_start_several_mappers.md.
  - Not checked: the witness of draft/bug/autoarray/interferometer_log_evidence_large_regularization_coefficient_cholesky.md, which this probably closes.

## Original prompt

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
