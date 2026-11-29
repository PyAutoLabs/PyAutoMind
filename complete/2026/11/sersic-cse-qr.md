## sersic-cse-qr
- issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/776
- completed: 2026-11-29
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/779
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/779

- **Root cause:** NumPy solved the CSE amplitude least-squares with `scipy.linalg.lstsq` (gelsd/SVD). On the ill-conditioned 80×50 matrix (cond 1e16–6e17), it truncated small singular values and returned a rank-deficient fit (rank 41–44/50), dropping the core components. Central κ was 37× too high for n = 0.6, so NumPy Sersic deflections were 5.8× off at 1e-4″ and ~1e-3 off at 1″. JAX (QR since #727) was right.
- **Fix (PyAutoGalaxy#779):** both backends use `xp.linalg.qr` + `solve_triangular`; JAX is unchanged. NumPy now matches JAX and a 40-digit mpmath reference (≤ 4e-5 at 1e-3″, ≤ 1e-6 beyond). Affected: Sersic, Exponential, DevVaucouleurs, SersicGradient (± Sph), plus the NFW CSE methods (their analytic default deflections are unchanged).
- **Lesson:** at cond ~1e17 even two QR implementations (LAPACK vs XLA) differ by ~1e-6 in amplitudes. Test the fitted κ and the amplitude difference relative to the largest amplitude, not rtol 1e-10.
- **Validation:** 19 new tests (11 fail on main); `test_autogalaxy` and `test_autolens` pass; smoke 59/59; independent mpmath check.
- **Out of scope:** n = 0.6 beyond r_max = 3.4″ (~1.7% at 10″) and n ≥ 2.5 at r ≤ 1e-4″, both shared by the two backends.

## Original prompt

# Sersic-family CSE deflections disagree between NumPy and JAX near the centre

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Difficulty: large
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: a test comparing NumPy, JAX and a reference for SersicSph/Exponential/DevVaucouleurs/SersicGradient at r = 1e-4 ... 10 R_eff, to a stated tolerance. `test_autogalaxy/profiles/mass/centre_audit.py` (on main since PyAutoGalaxy#770) prints the current np/jax differences.
Review-minutes: 25
Unattended: ready
Lane: any
Issued: 2026-11-29

# Sersic-family CSE deflections disagree between NumPy and JAX near the centre

Split out of PyAutoGalaxy#769 (mass-profile-centres) by the human's ruling (comment 7247810690); not a centre-convention bug, so not fixed there.

`deflections_yx_2d_from` NumPy vs JAX, relative difference (phase 1 audit, #769 comment 7247141999, section E):

| r (") | 1e-4 | 1e-3 | 1e-2 | 0.1 | 1 |
|---|---|---|---|---|---|
| SersicSph (n = 0.6, defaults) | 5.8 | 5.8e-2 | 4e-4 | 2.9e-3 | 4e-4 |
| ExponentialSph | 0.16 | 3e-3 | 3e-5 | 2e-6 | 1e-5 |
| DevVaucouleursSph | 1.4e-4 | 2e-6 | - | - | - |

At small r the JAX value matches the analytic inner limit alpha ≈ kappa0 r (checked by hand for SersicSph and ExponentialSph). The NumPy CSE decomposition is wrong near the centre and still about 0.3% off at 0.1". SersicGradient behaves the same way.

What to do: find why the NumPy CSE path diverges from the JAX path (different CSE fit, different evaluation, cancellation), make NumPy and JAX agree with a high-precision reference (mpmath or direct integration of kappa) from 1e-4" to several effective radii, and say which workspace/test baselines move and by how much (Sersic is the most used light-as-mass profile, so likelihoods of existing fits may move).

Witness: a test comparing NumPy, JAX and a reference for SersicSph/Exponential/DevVaucouleurs/SersicGradient at r = 1e-4 ... 10 R_eff, to a stated tolerance. `test_autogalaxy/profiles/mass/centre_audit.py` (on main since PyAutoGalaxy#770) prints the current np/jax differences.

<!-- formalised by the Intake (Conception) Agent on 2026-11-29 from file:/tmp/claude-1000/-home-jammy-Code-PyAutoLabs/2e178117-4431-464d-9817-017634962bbe/scratchpad/sersic.md -->
