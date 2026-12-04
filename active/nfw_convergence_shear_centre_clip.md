# Elliptical NFW convergence and shear are frozen within 1e-6 r_s of the centre

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Themes:
- mass-profiles
- cluster
- point-source
Difficulty: small
Autonomy: supervised
Priority: low
Status: formalised
Consequence: judge
Witness: for elliptical `NFW` (and `NFWMCRLudlow`, `NFWMCRScatterLudlow`), `convergence_2d_from` and `shear_yx_2d_from` agree with `jax.jacfwd` of the (exact) deflection, or an mpmath reference, to 1e-10 relative at radii 1e-12, 1e-9, 1e-6 and 1e-4 r_s from the centre, at several angles, for axis ratios 0.2 to 0.99, NumPy and JAX; finite at the exact centre; results at r >= 1e-4 r_s unchanged beyond round-off (dense-grid report).
Review-minutes: 15
Unattended: never
Epic: cluster-pointsolver-speed
Related: complete/2026/12/nfw-shear-foci.md (PyAutoGalaxy#831, fixed the foci and kept this centre clip "as before")
Filed: 2026-12-03
Issued: 2026-12-04
Issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/837
Lane: any

## Request (human, 2026-12-03)

"file this" — the finding from the point_solver_robust ral1 kernel check (`~/Science/Science/development/point_solver_robust/results/ral1/SUMMARY.md`, "Library against the project's kernels").

## Evidence

PyAutoGalaxy main 9feadf16 (also 67fcc7fc), NumPy, `ag.mp.NFW(centre=(0, 0), ell_comps=(0, (1-q)/(1+q)), kappa_s=1, scale_radius=1)`, points at radius r along angle atan2(0.8, 0.6), compared with `jax.jacfwd` of `deflections_yx_2d_from(xp=jnp)` (kappa = trace / 2, gamma from the Jacobian); the deflections agree with mpmath to 1e-14 here.

| q | r / r_s | `convergence_2d_from` | from the deflection | rel. error | shear rel. error |
|---|---|---|---|---|---|
| 0.5 | 1e-4 | 17.0746 | 17.0746 | 4e-16 | 1e-15 |
| 0.5 | 1e-6 | 25.4079 | 26.2849 | 3.3e-2 | 6.3e-2 |
| 0.5 | 1e-9 | 25.4079 | 40.1005 | 3.7e-1 | 3.9e-1 |
| 0.5 | 1e-12 | 25.4079 | 53.9160 | 5.3e-1 | 5.5e-1 |
| 0.9 | 1e-6 | 26.2133 | 26.9362 | 2.7e-2 | 1.7e-1 |
| 0.9 | 1e-12 | 26.2133 | 54.5673 | 5.2e-1 | 5.5e-1 |

Cause, `autogalaxy/profiles/mass/dark/nfw.py`: `convergence_2d_from` sets `|x1|, |x2| < 1e-6` to `1e-6` ("Avoid nans due to x=0"), so inside that box it returns the value at (1e-6, 1e-6) r_s; `shear_yx_2d_from` keeps the same clamp when both coordinates are within 1e-6 (documented "as before" in #831). The true kappa and gamma keep growing like ln(1/r).

## Why it matters (and why only a little)

Neither the triangle `PointSolver` nor the certified solver (PyAutoLens#909) uses these functions. For imaging the error sits deep inside a pixel. It matters for anything that evaluates a magnification, convergence or shear map at or near an NFW centre (magnification of an image beside a halo centre, kappa maps on fine grids, the analytic Jacobian as a check of autodiff), and it breaks a "convergence_2d_from = trace of the deflection Jacobian / 2" test near the centre.

## Fix direction (decide in the plan)

The closed form is finite for every semi-major radius a > 0; only a = 0 is singular. Clip the radius a (or both coordinates jointly) at a floor far below 1e-12 r_s instead of each coordinate at 1e-6, or use the small-a expansion; keep the exact centre finite and say in the docstring what it returns there. Same for the shear's centre branch. Check the spherical `NFWSph` path and `convergence_func` for the same pattern.

## Out of scope

The deflections (exact); the foci (fixed in #831).
