# CSE deflections unroll a loop that takes JAX minutes to compile

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Themes:
- mass-profiles
- jax-compile
Difficulty: small
Autonomy: supervised
Priority: high
Status: active
Consequence: judge
Witness: `jax.jit` of `LensCalc.einstein_radius_jit_from` for a lens with an `mp.Sersic` mass, all parameters traced, compiles in under 60 s on the laptop CPU (about 11 minutes before), and deflections and their gradients match the old ones to 1e-12 relative.
Review-minutes: 10
Lane: any
Filed: 2026-12-17
Issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/873
Issued: 2026-12-17
Related: PyAutoGalaxy#871 (same file), autolens_workspace#751 (found there), draft/refactor/autogalaxy/zero_contour_pytree_compile_cache.md (a different fault)

Human request (verbatim, 2026-12-17): "Do this task here: “Speed up Einstein radius compile for Sersic mass”"

## What is wrong

`MassProfileCSE._deflections_2d_via_cse_from` (`autogalaxy/profiles/mass/abstract/cse.py`) sums its 50 CSEs in a Python loop, so JAX traces 50 copies of the formula. The critical-curve solver differentiates them twice, and XLA's compile time explodes. `_convergence_2d_via_cse_from` has the same loop. Only the `effective_einstein_radius` latent and zero-contour critical curves are slow; results are right.

## Evidence (idle laptop CPU, compile cache off, main of 2026-12-17)

Patched in a scratch script; `mp.Sersic` with four traced parameters.

| | eigenvalue gradient: StableHLO lines | compile | Einstein radius compile |
|---|---|---|---|
| now | 17890 | 82.4 s | over 9 min isolated, not finished; 654 s inside a real fit |
| CSEs as one array | 1687 | 0.4 s | 3.3 s |
| QR fit replaced by constants, loop kept | 17562 | 91.0 s | not finished in 150 s |

So the loop is the cause, not the QR fit.

Run time and memory, 30000 points, batch of 20 lenses:

| | deflections | gradient | memory, deflections / gradient | NumPy |
|---|---|---|---|---|
| now | 6.0 ms | 56.5 ms | 481 / 2043 MB | 27.9 ms |
| amplitudes @ array | 5.8 ms | 45.1 ms | 485 / 2254 MB | 25.6 ms |
| `sum(axis=0)` | 11.7 ms | 49.3 ms | 979 / 2724 MB | 30.5 ms |

Largest relative change with the dot product: 1.1e-15 (JAX), 6.4e-15 (JAX gradient), 6.2e-16 (NumPy). GPU not measured.

## Fix

Compute all CSEs as one `(total_cses, points)` array and contract it with the amplitudes by a dot product, in the deflections and the convergence. #871 adds a CSE potential to the same file: write it the same way.
