`NFW.shear_yx_2d_from` (the HK24 closed form) was 0/0 at the foci: gamma_1 = -56 where kappa = 0.17, and wrong next to them. Main's 1e-6 clip also broke the minor axis at small radius (0.168 vs 0.0344 at q = 0.2). Fixed in PyAutoGalaxy#831:

- **NumPy:** HK24 on unclipped coordinates, with the Keeton Jacobian quadrature only where HK24 was measured worse than 1e-11 (within 0.08 r_s of a focus, |xi - 1| < 1e-3, r < 1e-2 r_s). About 2x main.
- **JAX:** quadrature for xi < 2, HK24 beyond. 73–96x main, compile in seconds. A faster route through the #820 `custom_jvp` was dropped until #830 was fixed.
- **Accuracy:** worst 1.1e-12 against mpmath.

Validation: PyAutoGalaxy 2724 passed.

- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/831

## Original prompt

# Elliptical NFW analytic shear is wrong next to the focal points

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
Witness: for elliptical `NFW` (and `NFWMCRLudlow`, `NFWMCRScatterLudlow`), `shear_yx_2d_from` is finite and agrees with an independent high-precision reference (mpmath of Keeton's 1-D Jacobian integrals, or the accurate Jacobian of PyAutoGalaxy#819) to 1e-8 relative at both foci (+-e r_s, 0) in the profile frame, at offsets 1e-12, 1e-9, 1e-6, 1e-3 r_s from them, and near the centre; over axis ratio 0.2 to 0.99 and position angle; NumPy and JAX. Results elsewhere unchanged beyond round-off (dense-grid report).
Review-minutes: 15
Unattended: never
Epic: cluster-pointsolver-speed
Related: PyAutoGalaxy#819 (deflections at the same points; `complete/2026/12/elliptical-singular-deflections.md`)
Filed: 2026-12-02
Issued: 2026-12-02
Issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/824
Lane: any

## What is wrong

PyAutoGalaxy#819 fixes the elliptical NFW deflections at the HK24 focal points, where the closed form is 0/0. The analytic shear `NFW.shear_yx_2d_from` (Heyrovsky & Karamazov 2024, `nfw_hk24_util.g1_g2_from`) uses the same closed form and is left unchanged there.

Evidence (PyAutoGalaxy main c7238891, NumPy), `ag.mp.NFW(centre=(0, 0), ell_comps=(0, 0.25), kappa_s=0.2, scale_radius=3.0).shear_yx_2d_from` at the focus (y, x) = (0, 2.4) and at +1e-9 in y: both return (-56.296, -0.1448), while the convergence there is 0.172 — the shear is wrong by orders of magnitude. The error is expected to be ~eps / delta^2 at distance delta from a focus (second derivatives of a removable 0/0).

## Fix to consider

- The shear is the trace-free part of the Jacobian. #819 adds an accurate position Jacobian of the deflections (a Keeton-integral quadrature near the foci, possibly replaced by a focus-anchored Taylor model). The shear can be formed from that Jacobian near the foci and from the HK24 closed form elsewhere, or from Keeton's integrals directly on NumPy.
- A closed-form shear with the singularity removed would be cheaper; whichever is used, test it at and next to the foci.
- Check whether anything in PyAutoLens (shear maps, weak-lensing helpers) calls `shear_yx_2d_from` for elliptical NFWs.

## Rules

No default changes; report the largest change over a dense grid per profile; re-run the mass-profile tests.
