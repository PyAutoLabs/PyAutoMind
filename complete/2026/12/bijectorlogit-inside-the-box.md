- completed: 2026-12-31
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1921
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1921

Cloud shift 2026-12-31-pm (`batches/2026-12-31-pm.md`). Merged on the human's command in chat ("2 prm"). Reviewed by a separate agent.

- **What changed:** `BijectorLogit` returns the upper limit where rounding took it above. The gradient is 0 there. Values and gradients inside the box are identical to before.
- **It was not rare:** by the same arithmetic about 15% of boxes with limits on a 0.05 grid within ±10 were affected.

## Original prompt

# BijectorLogit can return a value just outside the prior's box

Type: bug
Target: autofit
Repos:
- PyAutoFit
Themes:
- samplers
- jax
Difficulty: small
Autonomy: supervised
Priority: low
Status: formalised
Consequence: judge
Witness: `BijectorLogit.inverse` returns a value inside the closed box for any finite input, on NumPy and JAX, in a test that includes the box below; values and gradients inside the box are unchanged.
Review-minutes: 4
Unattended: ready
Lane: any
Filed: 2026-12-29

`BijectorLogit.inverse` works out `low + (high - low) * sigmoid(z)`. When the sigmoid rounds to 1, the result can round to just above `high`. The log prior is then minus infinity.

Reproduced on `main` (PyAutoFit `a37c4be7e`), with NumPy and JAX:

| `af.UniformPrior(-0.1, -0.0009934236363979886)` | `inverse` minus the upper limit | Log prior |
|---|---:|---:|
| z = 30 | -9e-15 | 0 |
| z = 37 | +5.4e-18 | -inf |

It is rare: it did not happen in 10,000 random boxes. `MultiStart*` gradient searches can use this bijector, as can any future NUTS with a transformed space. In a NUTS test it caused four divergences during warm-up.

**A fix to consider:** clip the result to the box, and check that the gradient still behaves.

Source: cloud Adaptation shift, 2026-12-29 (PyAutoLabs/autolens_profiling#603).
