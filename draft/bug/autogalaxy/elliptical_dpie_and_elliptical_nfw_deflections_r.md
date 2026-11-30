# Elliptical dPIE and elliptical NFW deflections return NaN or 0 at isolated off-centre points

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
Priority: high
Status: formalised
Consequence: judge
Witness: for `dPIEMassB0`, `dPIEMass` and elliptical `NFW`, deflections are finite and agree with an independent high-precision reference (mpmath) to 1e-10 arcsec at the singular points named below, at offsets of 1e-12, 1e-9, 1e-6 and 1e-3 arcsec from them in both axes, and at the centre of a zero-core elliptical dPIE (0, matching `Isothermal`), on the NumPy and JAX paths, over a sweep of axis ratio 0.2 to 0.99 and position angle; and `jax.grad` of the deflection is finite at those points.
Review-minutes: 15
Unattended: never
Epic: cluster-pointsolver-speed
Related: PyAutoGalaxy #769, #771, #774, #775 (mass-profile centres, merged 2026-11-29; records `complete/2026/11/mass-profile-centres.md`, `mass-profile-centres-p3.md`, `mass-profile-centres-p3b.md`), `draft/bug/autolens/pointsolver_for_grid_does_not_search_the.md`, `draft/feature/autolens_profiling/point_solver_evidence_move_the_point_solver.md`
Filed: 2026-11-30
Lane: any

## What is wrong

The centre fixes of 2026-11-29 made every mass profile exact at and near its centre. Two elliptical profiles still fail at isolated points AWAY from the centre, where their closed forms are 0/0 although the deflection itself is smooth.

1. **Elliptical dPIE** (`autogalaxy.profiles.mass.total.dual_pseudo_isothermal_mass.dPIEMassB0`, and `dPIEMass` which subclasses it; `deflections_yx_2d_from` -> `_ci05f`). On the profile's minor axis at distance 2 c sqrt(eps) from the centre, for c = ra and for c = rs, the complex ratio (q x + i(2 sqrt(eps) w - y/q)) / (x + i(2 c sqrt(eps) - y)) has numerator and denominator vanishing together. The result is NaN at the point and loses precision next to it. With ra = 0 the centre itself also returns NaN, whereas `Isothermal` and the spherical dPIEs return 0 there.
2. **Elliptical NFW** (`autogalaxy.profiles.mass.dark.nfw.NFW.deflections_2d_via_analytic_from`, Heyrovsky and Karamazov 2024 eqs. 30-31). At the two focal points (x', y') = (+-e_hk r_s, 0), e_hk = 2 sqrt(e) / (1 + e), the prefactor divides by ((x1 - e_hk)^2 + x2^2)((x1 + e_hk)^2 + x2^2) = 0. The result is 0 or NaN at the point and loses precision next to it.

A ray-traced grid can land on or within 1e-9 arcsec of these points (they move with the model, so a fit will hit them eventually), a NaN poisons a likelihood, and under JAX the gradient is NaN as well. The cluster workspace's Lenstool models are built from elliptical dPIEs.

## Evidence (2026-11-30, PyAutoGalaxy bf4d9552, NumPy path)

Script: `Science/development/point_solver_robust/scripts/_diagnostics_2026-11-30/library_removable_singularities.py` on the maintainer's workstation (library code only). Coordinates are (y, x) in arcsec.

- `ag.mp.dPIEMassB0(centre=(0.0, 0.0), ell_comps=(0.0, 1/3), ra=0.5, rs=10.0, b0=1.0)`:
  - at (0.5773502691896257, 0.0) = 2 ra sqrt(eps): returns [nan, nan]. At +1e-6 in y it returns 0.5212203 (alpha_y); the exact value at the point is 0.521219845 (mpmath). At +1e-12 it returns 0.52112989, wrong by 9e-5 arcsec.
  - at (11.54700538379251, 0.0) = 2 rs sqrt(eps): returns [nan, nan]. At +1e-6 it returns 0.46610507; at +1e-12 it returns 0.4675431, wrong by 1.4e-3 arcsec.
- Same profile with `ra=0.0`: at the centre (0.0, 0.0) returns [nan, nan] (at (1e-6, 0.0) it returns 1.0138); the rs point is NaN as above.
- `ag.mp.NFW(centre=(0.0, 0.0), ell_comps=(0.0, 0.25), kappa_s=0.2, scale_radius=3.0)`: at (0.0, 2.4) returns [0, 0]; at +-1e-3 in x it returns alpha_x = 0.50906 and 0.50901; at +1e-12 it returns 0.50893362, wrong by 1e-4 arcsec.
- Same with `ell_comps=(0.0, 0.5)`: at (0.0, 2.82842712474619) returns [nan, nan]; neighbours give 0.32778; at +1e-12 it returns 0.32775485, wrong by 3e-5 arcsec.

Over 28 random elliptical dPIEs the worst error at 1e-12 arcsec from the point was 0.9 arcsec (`Science/development/point_solver_robust/results/elliptical_summary.md`, "Library defect to file").

## Fix to consider

- Elliptical dPIE: the cancellation-free arctan / arctanh form (Keeton 2001) of the cored isothermal ellipsoid has neither fault and agrees with the current form elsewhere to 1e-14 arcsec; the profile is exactly K [PIE(ra) - PIE(rs)], and PIE(0) is the library `Isothermal`. A stable copy exists in the research project (`scripts/pie_elliptical.py`) and can be used as the reference, not copied blind.
- Elliptical NFW: evaluate the closed form with the removable singularity taken out analytically at the foci, or switch to a series there; the existing CSE route (`deflections_2d_via_cse_from`) is an independent check.
- Extend the centre audit test of #769 to these off-centre points, for every profile whose closed form has a removable singularity (search the other elliptical profiles for the same pattern while here).

## Rules

Results elsewhere must not change beyond round-off: report the largest change in deflection over a dense grid for each profile, and re-run the point-solver and mass-profile unit tests. No default changes.

<!-- formalised by the Intake (Conception) Agent on 2026-11-30 from file:/tmp/claude-1000/-home-jammy-Science/92737f1c-41b6-49d7-a10d-19a764e6c977/scratchpad/intake/sing.md -->
