The elliptical dPIE/PIE analytical Hessian (`_mdci05`, Lenstool port of Kassiola & Kovner Eq. 4.1.4) was NaN at the minor-axis points y' = 2 c sqrt(eps), and wrong next to them (-629.8 at 1e-9 from the point). Fixed in PyAutoGalaxy#827:

- **New Hessian:** the closed-form derivatives of the #820 arctan form, built from sums of non-negative terms, so there is no 0/0 and no 1/sqrt(eps). The dPIE difference is formed without far-field cancellation.
- **Accuracy:** 1.2e-15 against mpmath, and within 3.4e-15 of `jacfwd` of the deflections.
- **Behaviour changes:** the 1e-5 ellipticity floor is removed for the Hessian, so the default ell (0, 0) changes by about 1e-5, toward the correct value. A zero-core centre now returns inf, so magnification there is 0.

Validation: PyAutoGalaxy 2711 passed. The workspace smoke ran on main after the merge (see the session ledger).

Found, not fixed: the `dPIEMassB0Sph` Hessian cancels near the centre; `analytical_magnification_2d_from` raises on `Grid2DIrregular`.

- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/827

## Original prompt

# Elliptical dPIE / PIE analytical Hessian is NaN or wrong at the off-centre minor-axis points

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Themes:
- mass-profiles
- cluster
- point-source
Difficulty: medium
Autonomy: supervised
Priority: medium
Status: draft
Consequence: judge
Witness: for `dPIEMassB0`, `dPIEMass` and `PIEMass`, `analytical_hessian_2d_from` (and `analytical_magnification_2d_from`) is finite and agrees with an independent high-precision reference (mpmath, or `jax.jacfwd` of the fixed deflections from PyAutoGalaxy#819) to 1e-8 relative at the minor-axis points y' = 2 c sqrt(eps), c = ra and c = rs, at offsets 1e-12, 1e-9, 1e-6, 1e-3 from them, and at the centre of a zero-core profile where finite; over axis ratio 0.2 to 0.99 and position angle; NumPy and JAX. Results elsewhere unchanged beyond round-off (dense-grid report per profile).
Review-minutes: 15
Unattended: never
Epic: cluster-pointsolver-speed
Related: PyAutoGalaxy#819 (deflections at the same points; `complete/2026/12/elliptical-singular-deflections.md`)
Filed: 2026-12-02
Issued: 2026-12-02
Issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/823
Lane: any

## What is wrong

PyAutoGalaxy#819 fixes the elliptical dPIE / PIE deflections at the removable 0/0 on the minor axis (x' = 0, y' = 2 c sqrt(eps)), but leaves the Hessian alone. The Hessian `_mdci05` (Kassiola & Kovner 1993 Eq. 4.1.4, Lenstool port) has the same removable singularity.

Evidence (PyAutoGalaxy main c7238891, NumPy), `ag.mp.dPIEMassB0(centre=(0, 0), ell_comps=(0, 1/3), ra=0.5, rs=10.0, b0=1.0).analytical_hessian_2d_from` at (y, x) = (0.5773502691896257, 0.0) = 2 ra sqrt(eps) and at +1e-9 in y:

- hessian_yy: [nan, -629.81]; hessian_xy: [nan, 0]; hessian_yx: [nan, 0]; hessian_xx: [nan, 269.85]

The values at 1e-9 are garbage (the profile's convergence there is O(1)). `PIEMass.analytical_hessian_2d_from` uses the same `_mdci05`. `analytical_magnification_2d_from` inherits it.

## Fix to consider

Differentiate the cancellation-free arctan / arctanh form now used for the deflections (Keeton 2001; `_ci05` / `_ci05f` after #819). Its derivatives have closed forms with no 0/0: the Hessian of the softened isothermal ellipsoid is given in Keeton 2001 in terms of psi and the same denominators. Keep Lenstool's 1e-5 eps clamp only if still needed. Check the `jax.jacfwd` of the #819 deflections as the reference.

## Rules

No default changes; report the largest change over a dense grid per profile; re-run the mass-profile and point-solver tests.
