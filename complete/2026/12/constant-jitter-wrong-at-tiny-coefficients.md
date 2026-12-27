- completed: 2026-12-27
- library-pr: https://github.com/PyAutoLabs/PyAutoArray/pull/797
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/669
- pending-release: PyAutoArray@https://github.com/PyAutoLabs/PyAutoArray/pull/797

Cloud Growth shift of 2026-12-27. Merged on the human's approval in chat ("Yes do it all prm I approve").

- **What changed:** `Constant` and `ConstantSplit` add no diagonal jitter by default (a80fa9d0). `jitter=1.0e-8` gives the old matrices.
- **Effect:** the evidence was 7 to 26 too high at a coefficient of 1e-4. At 1 and above it is unchanged. Fits with either class start again when rerun, because their identifiers change.
- **Needs PyAutoLens#990:** without it, potential correction with a `Constant` source gives wrong evidences.
- **Known limit:** at 1e-6 with very high signal-to-noise, 12 of 768 one-source `Constant` fits fail, all on `RectangularUniform`. None did before.
- **Same PR, not in this prompt:** the regression of PyAutoArray#792 for two or more pixelized sources. Their level difference is now held in the evidence calculation, weighted by the data (40400a62, 96839555).

## Original prompt

# Constant and ConstantSplit evidences are too high at tiny coefficients

Type: bug
Target: PyAutoArray
Repos:
- PyAutoArray
Difficulty: medium
Autonomy: supervised
Priority: normal
Memory: wiki/methods/concepts/autodiff-implicit-diff.md
Status: formalised
Consequence: judge
Witness: log det H of Constant and ConstantSplit matches exact arithmetic to 0.01 for coefficients from 1e-6 to 1e6 on NumPy and JAX; evidences at a coefficient of 1 and above are unchanged; a zero coefficient still fits.
Review-minutes: 10
Unattended: ready
Lane: any

`Constant` and `ConstantSplit` always add 1e-8 to the diagonal of the regularization matrix H. The smoothing terms scale as the coefficient squared, so at tiny coefficients the 1e-8 is no longer small beside them. It then sets `log det H`, and the Bayesian evidence comes out too high. PyAutoArray#792 removed the same jitter from the six Adapt classes.

## Evidence

Measured on PyAutoArray `main` (d446a84b) with a fixed lens model, a 1250-pixel Delaunay mesh and the positive-only solver, on NumPy. The table shows how much higher the log evidence is than with no jitter.

| Coefficient | Constant, HST (slacs1430+4105) | Constant, JWST (COSMOS-Web ring) | ConstantSplit, HST | ConstantSplit, JWST |
|---|---|---|---|---|
| 1e-6 | 4880 | 3648 | 5474 | 4112 |
| 1e-4 | 158 | 129 | 349 | 289 |
| 1e-3 | 3.4 | 2.9 | 10.0 | 9.2 |
| 3e-3 | 0.48 | 0.39 | 1.6 | 1.5 |
| 0.01 | 0.05 | 0.04 | 0.18 | 0.17 |
| 1 and above | below 0.001 | below 0.001 | below 0.001 | below 0.001 |

No fit failed without the jitter. The default prior on the coefficient goes down to 1e-6.

## Who it affects

- **Data in electrons per second:** probably no results. The evidence was highest at coefficients of 1 to 10 in these runs, where the jitter does nothing.
- **Bright flux units, such as counts:** possibly. The best coefficient falls in proportion to the source brightness, so a source about 1e4 times brighter would have its best coefficient near 1e-3. This is by scaling and was not run for these two classes. For AdaptSplit it was run, and evidences were wrong by tens to over a hundred at source values around 1e4.

## Where

- `autoarray/inversion/regularization/constant.py`: `diag_vals = 1e-8 + ...`
- `constant_split.py`: calls `pixel_splitted_regularization_matrix_from` without `jitter`, so it takes that function's 1e-8 default.
- `abstract.py`: `regularization_row_sums_from` returns 1e-8 for these schemes. It must match the matrix.
- `constant_zeroth.py` adds the same 1e-8. It was not measured, and matters only if the zeroth coefficient is tiny too.

## Suggested fix

Do what PyAutoArray#792 did for the Adapt classes: a `jitter` argument, `None` by default, which adds nothing. Keep the 1e-8 if the coefficient is exactly zero, because H would be singular.

## Costs to state in the PR

- The new argument changes the model identifier, so rerunning a script with `Constant` or `ConstantSplit` would start that fit again. The Adapt change had the same cost.
- With more mesh pixels than the data constrain, fits at tiny coefficients may be rejected, as they now are for `Adapt` and `AdaptSplit` at about 1e-4 and below.

## Related

`complete/2026/12/adapt-fixed-jitter-wrong-at-tiny-coefficients.md` has the Adapt fix and its checks on real lenses.

Source: cloud Growth shift 2026-12-26 (PyAutoMind#667); filed at the human's request.

<!-- formalised by the Intake (Conception) Agent on 2026-12-27 from file:/tmp/claude-0/s/260907122181/scratchpad/intake/jitter.md -->
