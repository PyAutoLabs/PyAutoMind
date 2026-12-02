# NFW second-order gradient w.r.t. kappa_s alone still 2.5-2.9x pre-#820 run time

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Themes:
- mass-profiles
- jax
- point-source
Difficulty: small
Autonomy: supervised
Priority: low
Status: draft
Consequence: judge
Witness: For the #830 benchmark (jit(grad) w.r.t. kappa_s of the sum of 1/det(I - jacfwd(alpha)) over 200 points, NFW ell_comps (0, 0.25)), run time <= 2x pre-#820 (14c0f8ea), with compile time and the (kappa_s, ell_comps) case no worse than after #833 and the #819/#830 accuracy unchanged.
Review-minutes: 10
Unattended: never
Related: PyAutoGalaxy#830 / #832 / #833
Filed: 2026-12-02
Lane: any

## What is wrong

#832 and #833 brought NFW second-order derivatives back from 109 s compile / 27 ms run to within about 2x of pre-#820 for the (kappa_s, ell_comps) case. For the gradient with respect to kappa_s alone, run time is still 2.5–2.9x pre-#820: about 0.75 ms vs 0.26 ms. The #833 worker measured where it goes:
- The kernel's own derivative pass is about 2x pre-#820.
- The focus-fit coefficients add a fixed ~0.3 ms per call, independent of node count (8 nodes 0.20 ms, 29 nodes 0.31 ms), because XLA splits that work across ~17 small fused kernels.
- `lax.cond` would not help under `vmap`.

## Fix to consider

Fuse or simplify the coefficient computation (a single vectorised quadrature with the fit operator applied inside one kernel; fewer nodes with a lower degree where accuracy allows). Cache the coefficients when q is concrete. Or skip them when no point is inside the focus disk and q is static. Low priority: the absolute cost is sub-millisecond.
