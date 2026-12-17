## Shipped

The MGE potential matches the deflections for steep inner slopes: PyAutoLabs/PyAutoGalaxy#870 (issue PyAutoLabs/PyAutoGalaxy#869), merged 2026-12-17 together with `complete/2026/12/chameleon-clamp-gnfw-potential.md`, which carries the pending-release line.

- `MGEDecomposer.potential_2d_via_mge_from` spaces its nodes by the narrowest Gaussian width (t = (s / r) sinh(u asinh(r / s)), s = 10 sigma_min) and uses 30 of them, not 20. A spherical profile integrates its exact circular deflections.
- Largest relative |grad psi - alpha| at 0.2 to 3 arcsec, scale radius 10: 8e-9 at inner slope 2.0 (9e-4 before), 2e-7 at 2.4 (6e-3), 4e-7 at 2.5 (1e-2).
- Limit: beyond about 6 scale radii 30 nodes leave about 1e-4 for steep slopes, up to 3e-4 at scale radius 0.1. 40 nodes remove most of it, at twice the original cost.
- Cost: elliptical about 40% slower to run and less than half the JAX compile time; spherical at least 10 times faster.

## Original prompt

# gNFW MGE potential gradient drifts from the deflections for steep inner slopes

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Difficulty: medium
Autonomy: supervised
Priority: low
Status: active
Issued: 2026-12-17
Consequence: glance
Witness: for an elliptical gNFW with inner_slope 0 to 2.5, the finite-difference gradient of potential_2d_from matches deflections_yx_2d_from to 1e-4 relative at radii 0.2 to 3 arcsec

Found 2026-11-19 while fixing PyAutoGalaxy#729 (gNFW MGE inner-mass deficit). `MGEDecomposer.potential_2d_via_mge_from` (`autogalaxy/profiles/mass/abstract/mge.py`) gets psi by integrating the MGE deflection along the ray from the origin with a fixed 20-node Gauss-Legendre rule. For a steep cusp the integrand is sharply peaked near t = 0, so the rule loses accuracy. On main b9232172 (MGE-only, no #729 term), elliptical gNFW (ell_comps (0.1, 0.05), scale_radius 10), max relative |grad psi - alpha| at (0.3,0.4), (-1,1.5), (2,-0.5) is 2.3e-6 at inner_slope 1, 8.7e-4 at 2.0 and 6.3e-3 at 2.4. The #729 inner-mass term is exactly consistent (|grad - alpha| <= 4e-10), so this is the MGE potential's own quadrature. It matters for time delays and anything that uses the potential with steep cusps.
reproduce before fixing: the finite-difference check above on main; the n_quad argument cannot be raised from outside (IndexError at n_quad=200), so the nodes appear fixed at 20.
Fix: a cusp-aware substitution in the radial integral (e.g. t = s^k), or more nodes, or a closed-form per-Gaussian potential for the circular case; add the gradient-consistency test over inner_slope 0 to 2.5.
