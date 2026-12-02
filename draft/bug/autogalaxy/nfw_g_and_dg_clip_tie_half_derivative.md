# NFW _g_and_dg gives half the derivative exactly at sigma = +-0.3 (clip tie)

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Themes:
- mass-profiles
- jax
Difficulty: small
Autonomy: supervised
Priority: low
Status: draft
Consequence: judge
Witness: `jax.grad` of `nfw_elliptical_util._g_and_dg` (and `jacobian_quadrature`) at sigma = 1 - xi^2 = +-0.3 exactly, and at neighbours, agrees with finite differences / mpmath to 1e-12 relative.
Review-minutes: 10
Unattended: never
Related: PyAutoGalaxy#831, #833 (#833 fixed the same tie in _F_plain at sigma = -0.1)
Filed: 2026-12-02
Lane: any

## What is wrong

`_g_and_dg` in `autogalaxy/profiles/mass/dark/nfw_elliptical_util.py` uses `clip(sig, -SIG_G, SIG_G)`. At an exact tie, JAX splits the derivative of `clip` between the branches, so the derivative is half its value exactly at sigma = +-0.3. #833 fixed the same pattern in `_F_plain` (sigma = -0.1) by switching to `where`. This only matters exactly at those floating-point values, so it is low impact.

## Fix to consider

Replace `clip` / `maximum` with `where`-based selection, as #833 did. Add tests at the two tie points.
