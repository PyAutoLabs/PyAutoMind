#820's NFW `custom_jvp` built its focus Taylor coefficients by nested `jax.jacfwd`, so any second-order derivative was very slow. The gradient (incl. ell_comps) of a magnification sum took 109 s to compile and 27 ms to run, against 5.0 s / 1.8 ms before #820. It blocked the release. Found while fixing the NFW shear (#824). Fixed in two phases:

- **Phase 1, PyAutoGalaxy#832:** a least-squares quartic fit of the quadrature at 29 nodes replaces the Taylor model (more accurate: 4e-15 vs 5e-12), plus symbolic zeros. Brought it to 16 s / 5.8 ms.
- **Phase 2, PyAutoGalaxy#833:** the stable kernel shares its geometry between branches, N_SER goes 26 -> 18 (proven bound), there is power-of-2 scaling, and the focus-fit quadrature is unrolled. Brought it to 7.5 s / 2.1 ms.

Values are within 3.3e-15 of #820, with the same accuracy against mpmath. A jaxpr-size guard test (< 7000 equations) prevents a relapse. The remaining gap, kappa_s-only run time at 2.5–2.9x pre-#820, is drafted as `draft/bug/autogalaxy/nfw_second_order_kappa_s_run_time.md`.

Validation: PyAutoGalaxy 2798 passed; PyAutoLens point 359 passed. #833 was merged after main (#831) was merged into it to clear GitHub's conflict flag.

- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/832
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/833

## Original prompt

# NFW custom_jvp (PyAutoGalaxy#820) makes second-order JAX gradients 20x slower to compile and 15x slower to run

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Themes:
- mass-profiles
- jax
- point-source
- cluster
Difficulty: medium
Autonomy: supervised
Priority: high
Status: draft
Consequence: judge
Witness: for elliptical `NFW`, `jax.jit(jax.grad(f, argnums=(kappa_s, ell_comps)))` of f = sum over 200 points of 1/det(I - jacfwd(deflections)) compiles in <= 2x and runs in <= 2x the pre-#820 time (14c0f8ea: 5.0 s compile, 1.8 ms run on the laptop; kappa_s alone 1.4 s / 0.5 ms), while the #820 Witness still holds (deflection values to 1e-10, position Jacobian to 1e-8 relative at and next to the foci) and the gradient agrees with finite differences.
Review-minutes: 15
Unattended: never
Related: PyAutoGalaxy#819 / #820 (merged 2026-12-02, pending release), #824 (NFW shear, where this was found)
Filed: 2026-12-02
Issued: 2026-12-02
Issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/830
Lane: any

## Blocks the next PyAutoGalaxy release

#820 is merged with `pending-release`. Releasing it as is ships this slowdown to every gradient-based fit whose likelihood uses NFW magnifications or any derivative of the deflections (point-source flux / magnification likelihoods, critical curves under grad, the cluster point-solver epic).

## What is wrong

#820 gave the elliptical NFW deflections a `jax.custom_jvp` (`nfw_elliptical_util.nfw_frame_jax`) whose position derivative near the foci comes from a 3rd-order Taylor model; its coefficients are computed per call by nested `jax.jacfwd` of the Keeton quadrature (`_focus_taylor_coefficients`). First derivatives are cheap (jacfwd 3.7x main). But differentiating the jvp rule again (any gradient of a quantity that already uses `jacfwd` of the deflections) differentiates those nested jacfwd coefficients once more, w.r.t. q (ell_comps) and through everything else.

Measured 2026-12-02 on the laptop, f = sum over 200 random points of 1/det(I - jacfwd(alpha)), NFW(ell_comps=(0, 0.25), kappa_s=0.2, scale_radius=3):

| | pre-#820 (14c0f8ea) | main after #820 (9e2f7603) | Isothermal (main) |
|---|---|---|---|
| jit(grad w.r.t. kappa_s): compile / run | 1.4 s / 0.5 ms | 9.4 s / 2.0 ms | 0.8 s / 0.3 ms |
| jit(grad w.r.t. kappa_s, ell_comps): compile / run | 5.0 s / 1.8 ms | 108.9 s / 26.9 ms | 2.3 s / 1.7 ms |

The #824 worker found the same thing for the shear: jit(grad) of the summed shear w.r.t. all parameters took 340 s to compile.

## Fix to consider

- Stop the q-derivative from flowing through the nested jacfwd Taylor coefficients: e.g. give the coefficients their own `custom_jvp`/`custom_vjp` (q-tangent from a cheaper closed form, finite difference in q at fixed coefficient order, or zero where the Taylor branch is unselected), or compute the coefficients analytically / with a lower nesting depth.
- Or restructure so the Taylor branch is evaluated only for points inside the radius (it is selected for a vanishing fraction of points) without tracing the full nested coefficient graph into every second-order derivative.
- Keep the first-order accuracy and cost of #820 (Witness of #819) and test second-order compile/run time in CI (a timing guard or a jaxpr-size guard).

## Rules

No default changes; report compile and run times before/after for first- and second-order derivatives; re-run the mass-profile and point-solver tests.
