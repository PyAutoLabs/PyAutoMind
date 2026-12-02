# dPIEMassB0Sph analytical Hessian cancels near the centre

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Themes:
- mass-profiles

Difficulty: small
Autonomy: supervised
Priority: medium
Status: draft
Consequence: judge
Witness: `dPIEMassB0Sph.analytical_hessian_2d_from` (and `dPIEMassSph`) agrees with mpmath (or `jax.jacfwd` of the spherical deflections) to 1e-12 relative at radii 1e-12 to 1e3 x ra, including r -> 0 where it tends to the central convergence; elsewhere unchanged beyond round-off.
Review-minutes: 10
Unattended: never
Related: PyAutoGalaxy#827 (elliptical Hessian rewrite, where this was found)
Filed: 2026-12-02
Lane: any

## What is wrong

Found while fixing the elliptical Hessian (#827). The spherical `dPIEMassB0Sph.analytical_hessian_2d_from` cancels at small radius. At ra = 0.05, rs = 5, b0 = 0.3, where the true value is kappa_0 = 3.0:
- at r = 1e-9 it returns hyy = 3.364 and hxx = 0;
- at r = 1e-7 it returns 2.9968 and 3.0144.

The elliptical class at ell_comps = (0, 0) returns 3.0 there after #827. The existing test compares the two only at r >= 0.2.

## Fix to consider

Use the cancellation-free closed form from #827 (`_pie_hessian_unit` / `_pie_hessian_unit_difference` at eps = 0), or a series for small r. Add a small-radius test against the elliptical class at ell_comps = 0.
