- completed: 2026-12-26
- library-pr: https://github.com/PyAutoLabs/PyAutoArray/pull/792
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/667

One of six fixes in PyAutoArray#792, merged on 2026-12-26 on the human's `/prm`. Its pending release is tracked in `adapt-fixed-jitter-wrong-at-tiny-coefficients.md`.

- **What changed:** where H is negligible (below 1e-7 of the data's constraint), JAX gives the constant mode's level to the pixel the data constrain most, not to the most regularized pixel.
- **Witness met:** the largest error in `log det(F+H)` against 60-digit arithmetic, for coefficients of 1e-6 to 100, fell from 4.9e-3 to 4.7e-9 at default noise, and from 2.1 (6 of 36 NaN) to 5.0e-12 at 100 times lower noise.
- **For users:** JAX evidences at tiny coefficients change by up to about 1.
- **Left:** with two mappers at the lowest noise, an error of 0.03 to 0.1 remains, which looks like rounding in F.

## Original prompt

# JAX log det of F+H is inaccurate at tiny regularization coefficients

Type: bug
Target: PyAutoArray
Repos:
- PyAutoArray
Themes:
- pixelization
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: JAX log det(F+H) matches a 50-digit reference to 1e-6 for coefficients 1e-6 to 0.03, including at 100x lower noise, with no NaN where NumPy is finite.
Review-minutes: 8
Unattended: ready
Lane: any
Blocked-by: PyAutoArray#776
Filed: 2026-12-24

At coefficients of about 1e-6 to 0.03, JAX's `log det(F+H)` is wrong while NumPy's is right to 1e-6 or better. The matrix F+H is the same on both backends (identical 50-digit log determinants), so the fault is in the factorization. It happens with and without `jit`.

| Noise | Largest evidence error |
|---|---|
| Default | 1e-3 |
| 10x lower | 0.013 |
| 100x lower | 0.52, and 5 of 160 points are NaN in JAX only |

Likely cause, not proven: since #770 JAX always separates the constant mode, while NumPy does so only when needed. That switch is in `@PyAutoArray/autoarray/inversion/inversion/abstract.py`, which PyAutoArray#776 changes.

Possibly related, not confirmed: one unlensed Delaunay fit with mesh vertices exactly on data pixels gave log evidence -4325.71 in NumPy and -3948.44 in JAX, although its matrices and chi-squared agreed. A quick attempt to reproduce it on a small imaging fit found no difference.

Related: `draft/bug/autoarray/adapt_fixed_jitter_wrong_at_tiny_coefficients.md` is about the fixed jitter in `log det H`, on both backends.

Source: cloud Growth run, 2026-12-24 (12 bugs); filed at the human's request.
