# LensCalc critical curves are wrong for multi-plane lenses

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Difficulty: small
Autonomy: supervised
Priority: high
Status: formalised
Consequence: judge
Witness: for a lens with two deflector planes the determinant of the Jacobian on the drawn tangential critical curve is near zero (median below 1e-3, from 1e-2 on main), and single-plane curves and Einstein radii are unchanged to numerical precision.
Lane: local-dev
Filed: 2026-12-16
Issued: 2026-12-16
Issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/864

## Request

The human approved this in chat on 2026-12-16, after asking whether the line-of-sight shear code (PyAutoLens#927) should use `LensCalc`: "Yes build it". It replaces a `LensCalc` subclass and several plot-module edits in that work.

## Problem

`LensCalc` computes the eigenvalues of the lensing Jacobian as 1 - kappa -+ |gamma|, which assumes a symmetric Jacobian. Multi-plane deflections have a rotation omega, so the general eigenvalues are 1 - kappa -+ sqrt(gamma^2 - omega^2). The critical curves, caustics and Einstein radii of multi-plane lenses are therefore slightly wrong. `magnification_2d_from` is already general. The shear from the Hessian uses H_xy alone, which is gamma_2 plus or minus omega.

| Lens | Median determinant on the drawn tangential curve |
|---|---|
| One lens plane | 1.8e-4 |
| Two deflector planes | 1.0e-2 |

## Fix

One function for the eigenvalues, from the four Hessian components, used by the NumPy path, the JAX zero-contour path and its starting guess. The shear uses gamma_2 = (H_xy + H_yx) / 2.

## Not in scope

`einstein_radius_from` adds up the radii of all curves, and loops where the eigenvalues are complex are not critical curves: `draft/bug/autogalaxy/einstein_radius_sums_spurious_multi_plane_loops.md`.
