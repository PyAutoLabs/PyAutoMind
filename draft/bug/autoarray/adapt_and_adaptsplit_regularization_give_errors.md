# Adapt and AdaptSplit regularization give errors or NaN evidence at coefficients…

Type: bug
Target: PyAutoArray
Repos:
- PyAutoArray
- PyAutoGalaxy
Difficulty: medium
Autonomy: supervised
Priority: normal
Memory: wiki/methods/concepts/autodiff-implicit-diff.md
Status: formalised
Consequence: judge
Witness: on the interferometer lens described below, `Adapt` and `AdaptSplit` with inner = outer = c give a finite evidence that agrees between NumPy and JAX to 1e-4 relative for every c the default priors allow, on rectangular and Delaunay meshes.
Review-minutes: 9
Unattended: ready
Lane: any

Adapt and AdaptSplit regularization give errors or NaN evidence at coefficients of 1e4 and above, which the default priors allow

## Evidence (main, 2026-12-22)

An interferometer dataset fitted with the true lens model and inner = outer = c, NumPy / eager JAX log evidence. The correct limit is about -3153.7:

| | c=1e3 | 1e4 | 1e5 | 1e6 |
|---|---|---|---|---|
| rectangular, Adapt | -3153.7026 / -3153.7028 | LinAlgError / NaN | -3159.86 / -3159.77 | LinAlgError / NaN |
| Delaunay, Adapt | -3153.8160 / -3153.8156 | -3153.91 / NaN | LinAlgError / -3159.95 | LinAlgError / NaN |
| Delaunay, AdaptSplit | -3153.8162 / -3153.8163 | LinAlgError / -3174.44 | LinAlgError / NaN | LinAlgError / NaN |

`Constant` and `ConstantSplit` no longer fail: PyAutoArray#682 fixed them (0 failures in 120 random lenses up to 1e6).

## Likely cause (inferred, not isolated)

The Adapt weights are already squared and the regularization matrix H squares them again, so H scales as c^4. #682 covers log det H, so the failure is probably in the curvature plus regularization matrix F+H, where round-off in H exceeds the data's constraint on the constant mode. Confirm this first.

The default priors in PyAutoGalaxy `autogalaxy/config/priors/regularization/adapt*.yaml` are LogUniform from 1e-6 to 1e6 for `inner_coefficient` and `outer_coefficient`. The wrong finite values seen were all too low, so they are unlikely to win a search, but a search loses the points that fail.

## Options (the human chooses)

- (a) Lower the prior upper limits of the Adapt family. Cheap, but it changes a default and seeded results. Suggested first choice.
- (b) Handle the constant mode of F+H exactly in the solve and log det, using H*1 = 0. General, but it touches every inversion path.

Also check `AdaptPower`, `AdaptSplitPower`, `AdaptSplitZeroth` and `AdaptSplitZerothPower`, which have the same limits and were not tested.

Found while closing `draft/bug/autoarray/interferometer_log_evidence_large_regularization_coefficient_cholesky.md`.

<!-- formalised by the Intake (Conception) Agent on 2026-12-22 from file:/tmp/claude-0/s/385619322880/scratchpad/intake/adapt.txt -->
