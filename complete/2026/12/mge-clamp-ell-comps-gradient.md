## Shipped

Correct JAX `ell_comps` gradients near (0, 0) for every MGE and Gaussian mass profile: PyAutoLabs/PyAutoGalaxy#862 (issue PyAutoLabs/PyAutoGalaxy#860).

- Cause: the axis ratio was held at 0.9999 for |`ell_comps`| below 5e-5 while the position angle stayed live, so the gradient across `ell_comps` was too large by 5e-5 / |`ell_comps`|, a factor of 5000 at (0, 0).
- Fix, JAX only: above an axis ratio of 0.9999 the deflections and potential are interpolated in ellipticity between the exact circular form and the ellipse at the clamp, with each Gaussian's mass conserved. Removing the clamp, as #777 did for `PIEMass`, does not work here (about 10% wrong at 1e-8).
- Convention at exactly (0, 0): the limit along positive `ell_comps[1]`, as `NFW` already has.
- NumPy values bit-identical; JAX values below 5e-5 move by up to 8.4e-5 relative, towards the truth. Largest remaining gradient error 1e-3, in the `SersicCore` potential 15 arcsec out.
- 15 new tests, all failing on the old main. PyAutoGalaxy suite 3074 passed, 3 skipped; PyAutoLens 1351 passed, 1 xfailed; 11 workspace scripts pass; CI green on the merge with PyAutoGalaxy#861.

Left: the Chameleon profiles have the same fault at about 300 to 500 times, in `draft/bug/autogalaxy/q_clamp_and_bare_sqrt_ellipticity_grad_sweep.md`.

- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/862

## Original prompt

# JAX gradient with respect to ell_comps is wrong near (0, 0) for every MGE and Gaussian mass profile

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Themes:
- mass-profiles
- jax
Difficulty: small
Autonomy: supervised
Priority: high
Status: active
Consequence: judge
Witness: The JAX Jacobian of the deflections of gNFW (several slopes), cNFW, SersicCore and Gaussian with respect to ell_comps, at (0, 0) and at |e| from 1e-8 to 1e-3, agrees to 1e-3 relative with a direct quadrature of the same convergence that has no axis-ratio clamp; NumPy values are unchanged, and JAX values at axis ratio below 0.9999 are unchanged to round-off.
Review-minutes: 10
Unattended: never
Related: PyAutoGalaxy#631 / #634 / #774 / #856
Split-from: item 3 of draft/bug/autogalaxy/q_clamp_and_bare_sqrt_ellipticity_grad_sweep.md
Filed: 2026-12-16
Issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/860
Issued: 2026-12-16
Lane: any

## Request (verbatim)

Fix the wrong JAX gradient of `ag.mp.gNFW` with respect to `ell_comps` at exactly (0, 0) in PyAutoGalaxy. Establish the real cause first. `autogalaxy/profiles/mass/stellar/gaussian.py` (about line 204) has the same clamp: check whether `mp.Gaussian` and the other users of the MGE decomposition are affected, and fix them too if the cause is shared.

Done means:
- JAX gradients at (0, 0) agree with a correct reference. The convergence depends on |e| in the major-axis convention, so the function may have a genuine cusp at (0, 0) where one-sided derivatives differ; work out what the right value is rather than assuming central differences, and say so in the plan.
- A regression test that fails on current main, covering (0, 0), very small ellipticities and several slopes.
- NumPy values are unchanged, and JAX values away from the near-circular limit are unchanged. Report any value that moves near the limit.
- Full PyAutoGalaxy suite passes, the PyAutoLens unit tests pass against the branch, and a PR is open on PyAutoGalaxy. Do not merge it: the user merges with `/prm`.

## Cause (measured 2026-12-16 on main 8f85c8fd)

`MGEDecomposer.axis_ratio` and `Gaussian.axis_ratio` freeze q at 0.9999 once |e| < 5e-5, but the position angle stays live and its derivative goes as 1/|e|. The field therefore keeps the quadrupole of a q = 0.9999 ellipse while the angle turns arbitrarily fast, so the derivative across the direction of e is too large by 5e-5 / |e|. At exactly (0, 0) `convert._nudge_off_origin` sets |e| = 1e-8, which gives a factor 5000 (Gaussian: true -0.5267, JAX -2633.9). The derivative along e loses its q dependence instead.

The whole region |e| < 5e-5 is wrong, not only (0, 0): at (1e-5, 1e-5) gNFW (inner_slope 1.0) gives -2.32 where the truth is -0.996. The earlier evidence said (1e-5, 1e-5) agreed with finite differences; those were differences of the clamped function.

Affected: deflections and potentials of gNFW, cNFW, SersicCore and their MCR variants; deflections, convergence and potential of Gaussian and GaussianGradient; the potentials of NFW and of the light-and-mass Sersic family.

## Not covered here

Items 1, 2, 4 and 5 stay in the original prompt. The Chameleon clamp (item 2) has the same mechanism, at a factor of about 500.
