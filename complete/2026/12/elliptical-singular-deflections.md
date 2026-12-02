Elliptical dPIE/PIE and elliptical NFW deflections were 0/0 at isolated off-centre points, returning NaN, 0 or values wrong by up to the size of the deflection. For the dPIE/PIE these are on the minor axis at y' = 2 c sqrt(eps) (c = ra, rs) and at a zero-core centre; for the NFW they are the foci (+-e r_s, 0). Fixed in PyAutoGalaxy#820:

- **dPIE/PIE:** Keeton (2001) arctan/arctanh form, with dPIE = K[PIE(ra) - PIE(rs)] subtracted through difference identities.
- **NFW:** a cancellation-free HK24 kernel (`nfw_elliptical_util`).
- **NFW derivative under JAX:** a `custom_jvp` that uses a focus-anchored Taylor Jacobian from Keeton's integrals near the foci and autodiff elsewhere.

Results:

- **Witness:** values within 1.6e-15 arcsec of mpmath and `jacfwd` within 1.7e-12 relative, at the points and at offsets 1e-12 to 1e-3, for q from 0.2 to 0.99, on NumPy and JAX. The limits are 1e-10 and 1e-8.
- **Elsewhere:** dense-grid changes of 6e-15 to 9e-12 relative. That is the old code's own round-off: at each worst point the new value is within 8e-16 of mpmath.
- **Cost:** NFW `jacfwd` takes 3.7x main (down from 64x with the first quadrature version); JAX deflections take 3.6x main.
- **Tests:** PyAutoGalaxy 2684 passed; PyAutoLens point 359 passed. Smoke: 4 of 5 workspaces passed. The fifth hit one timeout under contention; the script passes alone in 283 s and uses no changed code.

Follow-ups queued: `draft/bug/autogalaxy/dpie_pie_analytical_hessian_nan_at_off_centre_points.md`, `draft/bug/autogalaxy/nfw_elliptical_analytic_shear_wrong_at_foci.md`, `draft/bug/autogalaxy/power_law_broken_deflections_wrong_at_high_ellipticity.md` (found by the elliptical-profile scan).

- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/820

## Original prompt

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
Witness: for `dPIEMassB0`, `dPIEMass` and elliptical `NFW`, deflections are finite and agree with an independent high-precision reference (mpmath) to 1e-10 arcsec at the singular points named below, at offsets of 1e-12, 1e-9, 1e-6 and 1e-3 arcsec from them in both axes, and at the centre of a zero-core elliptical dPIE (0, matching `Isothermal`), on the NumPy and JAX paths, over a sweep of axis ratio 0.2 to 0.99 and position angle; and the JAX derivative of the deflection with respect to position (`jax.jacfwd`) is finite at those points and agrees with a high-precision reference to 1e-8 relative there and at the same offsets (finite alone is not enough: see the 2026-12-02 update).
Review-minutes: 15
Unattended: never
Epic: cluster-pointsolver-speed
Related: PyAutoGalaxy #769, #771, #774, #775 (mass-profile centres, merged 2026-11-29; records `complete/2026/11/mass-profile-centres.md`, `mass-profile-centres-p3.md`, `mass-profile-centres-p3b.md`), `draft/bug/autolens/pointsolver_for_grid_does_not_search_the.md`, `draft/feature/autolens_profiling/point_solver_evidence_move_the_point_solver.md`
Filed: 2026-11-30
Issued: 2026-12-02
Issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/819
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

## Update 2026-12-02: the NFW fault is much larger than recorded above, and the fix is worked out

Still present on PyAutoGalaxy main at 14c0f8ea (2026-12-02), for both profiles: the elliptical dPIE example above still returns [nan, nan] at (0.5773502691896257, 0.0).

For the elliptical NFW the 2026-11-30 evidence understated the fault. The error does not stay at 1e-4 arcsec: within about 1e-9 r_s of a focus the library result is wrong by an amount of order the deflection itself, and at the exact focus it returns a finite wrong value, 0 or NaN depending on the axis ratio. Library (14c0f8ea, NumPy path) against the corrected form below, `ag.mp.NFW(centre=(0.0, 0.0), ell_comps=(0.0, e), kappa_s=0.2, scale_radius=3.0)`, alpha_x in arcsec at offsets (dy, dx) from the focus on the x axis:

| ell_comps[1] | focus x | offset (dy, dx) | library | correct | error |
|---|---|---|---|---|---|
| 0.25 | 2.4 | (0, 0) | 0 | 0.5090354889 | 0.51 |
| 0.25 | 2.4 | (1e-12, 1e-12) | 0.6652 | 0.5090354889 | 0.16 |
| 0.25 | 2.4 | (1e-10, 0) | 0.8210 | 0.5090354889 | 0.31 |
| 0.25 | 2.4 | (0, 1e-8) | 0.5090354743 | 0.5090354892 | 1.5e-8 |
| 0.25 | 2.4 | (1e-6, 1e-6) | 0.5090043 | 0.5090355 | 3.1e-5 |
| 0.25 | 2.4 | (1e-3, 0) | 0.50903542815 | 0.50903542809 | 6e-11 |
| 0.5 | 2.82842712474619 | (0, 0) | 0.5625 | 0.3277816347 | 0.23 |
| 0.5 | 2.82842712474619 | (1e-10, 0) | 0.4013 | 0.3277816347 | 0.074 |
| 0.1 | 1.7248787237282066 | (0, 0) | -1.485 | 0.5913818008 | 2.1 (wrong sign) |
| 0.1 | 1.7248787237282066 | (1e-10, 0) | 1.5744 | 0.5913818008 | 0.98 |

Over a wider sweep (axis ratio 0.2 to 1, 24 foci, random directions, against a 32-digit mpmath evaluation of Keeton's 1-D integrals) the library is wrong by up to 238 times |alpha| at 1e-12 r_s from a focus and 200 times at 1e-10 r_s; at the exact focus it returned NaN for 12 of 24 and a wrong finite value for the other 12 (that sweep ran at 5e532c7a). Source: `Science/development/point_solver_robust/results/elliptical_nfw_summary.md` section 1, raw `results/elliptical_nfw/deflection.json`.

Three further findings from the same work:

- **Derivatives.** A formula that is accurate in value is not automatically accurate under autodiff next to a focus. JAX autodiff of the corrected value formula below returns a zero Jacobian at the exact focus and is wrong by about 1e-15 e / d at distance d r_s from it (6e-4 at 1e-12 r_s, 1.5e-9 at 1e-6 r_s); on a 1e15 solar-mass cluster halo the magnification is then wrong by 33 % at the focus. So the fix must supply the derivative separately there (see below), and the Witness now asks for derivative accuracy, not only finiteness.
- **A second, small loss of accuracy** in the same closed form: as q -> 1 the prefactor 1 / |z^2 - e^2|^2 amplifies round-off near the centre (relative error 3.5e-13 at q = 0.999, 2.5e-11 at q = 0.99999, at r about 4e-4 r_s). The corrected form has none and is exactly the spherical NFW at q = 1.
- **The CSE route is not a check near the centre.** `deflections_2d_via_cse_from` agrees to 6e-6 (median) for 0.005 r_s <= r < 7.5 r_s, its fit range, and is wrong by 63 % (median) below 0.005 r_s. Use it as a convention check only, inside that range.

### The corrected elliptical NFW formula

Convention, checked against the library: kappa = 2 kappa_s g(xi / r_s), xi^2 = x'^2 + y'^2 / q^2 with x' along the major axis (kappa_s and r_s are major-axis quantities), q = (1 - eps) / (1 + eps), eps = |ell_comps| unclipped, e = sqrt(1 - q^2).

In the profile frame, in units of r_s, with z = x1 + i x2 and alpha* = alpha_x - i alpha_y, the library's eqs. (HK24 30-31) are exactly

    alpha* = 4 kappa_s N(z) / (z^2 - e^2),
    N = F(xi) A + q z [ln|z| - ln(1 + q) - i f3],   A = q^2 x1 + i x2,
    f3 = arctan(x1 x2 (1 - q) / (q x1^2 + x2^2)),   F(xi) = arccosh(1/xi) / sqrt(1 - xi^2)  (arccos form for xi > 1).

N vanishes at both foci z = +-e together with z^2 - e^2, so the singularity is removable; the library forms N as O(1) terms that cancel, and divides by |z^2 - e^2|^2. Cancellation-free form for xi < 1, with s = sqrt(1 - xi^2), lambda = ln(xi / |z|) = (1/2) log1p(e^2 x2^2 / (q^2 |z|^2)), Ds = s - q = (e^2 - xi^2) / (s + q), xi^2 - e^2 = (x1 - e)(x1 + e) + x2^2 / q^2, DPsi = ln(1 + s)/s - ln(1 + q)/q = [q log1p(Ds / (1 + q)) - Ds ln(1 + q)] / (q s):

    N = [ln(xi) Ds / (q s) + DPsi] A - i (e^2 x2 / q) ln(xi / (1 + q)) - q z (lambda + i f3).

Every term carries a factor that vanishes at both foci and is formed from exactly computed small quantities. Form z^2 - e^2 as (z - e)(z + e) and divide by Smith's method. Use the plain N for s <= 0.1 (far from both foci for q >= 0.2), with F by its series near xi = 1. At the exact floating-point focus use the limit

    alpha(+-e r_s, 0) = +-(2 e / q) [ln((1 + q) / e) - q / (1 + q)] kappa_s r_s  along x',  alpha_y' = 0,

and alpha = 0 at z = 0, each selected with a double `where` so derivatives stay finite.

Measured accuracy of this form: 6.9e-15 relative at worst over 1,054 mpmath reference points (q 0.2 to 1, r 1e-12 to 1e3 r_s, exact foci, 1e-14 to 1e-3 r_s from them, the centre), NumPy and JAX; checked again independently at 65 points (worst 2.0e-15).

Derivative: in the research copy the position Jacobian is supplied through `jax.custom_jvp`, from Keeton's 1-D Jacobian integrals (regular at the foci; fixed-node tanh-sinh quadrature, so it works under jit and vmap) for xi < 2 and plain autodiff beyond. Measured: at most 10.4 eps max(1, |J|) over 200,000 points weighted to the foci, the centre and q -> 1, for `jacfwd` and `jacrev`; values bit-identical to the value formula. A closed-form derivative with the singularity removed would be cheaper and is open; whichever is used, test it at and next to the foci.

Reference copies, to read and test against, not to copy blind (research code, stacked-parameter API, not the library's): `Science/development/point_solver_robust/scripts/nfw_elliptical.py` (values; `nfw_frame`, `nfw_defl_profile`, and an mpmath reference `nfw_frame_mp`), `scripts/nfw_elliptical_jac.py` (derivative; `nfw_frame_j`, mpmath reference `jac_mp`), tests `scripts/test_nfw_elliptical.py` and `scripts/test_nfw_elliptical_jac.py`.

## Fix to consider

- Elliptical dPIE: the cancellation-free arctan / arctanh form (Keeton 2001) of the cored isothermal ellipsoid has neither fault and agrees with the current form elsewhere to 1e-14 arcsec; the profile is exactly K [PIE(ra) - PIE(rs)], and PIE(0) is the library `Isothermal`. A stable copy exists in the research project (`scripts/pie_elliptical.py`) and can be used as the reference, not copied blind.
- Elliptical NFW: use the cancellation-free form in the 2026-12-02 update above (worked out and tested since this was filed), and supply the position derivative separately next to the foci. The CSE route (`deflections_2d_via_cse_from`) is a convention check inside 0.005 to 7.5 r_s only. The same closed form serves `NFWMCRLudlow` and `NFWMCRScatterLudlow`, which inherit it.
- Extend the centre audit test of #769 to these off-centre points, for every profile whose closed form has a removable singularity (search the other elliptical profiles for the same pattern while here).

## Rules

Results elsewhere must not change beyond round-off: report the largest change in deflection over a dense grid for each profile, and re-run the point-solver and mass-profile unit tests. No default changes.

<!-- formalised by the Intake (Conception) Agent on 2026-11-30 from file:/tmp/claude-1000/-home-jammy-Science/92737f1c-41b6-49d7-a10d-19a764e6c977/scratchpad/intake/sing.md -->
