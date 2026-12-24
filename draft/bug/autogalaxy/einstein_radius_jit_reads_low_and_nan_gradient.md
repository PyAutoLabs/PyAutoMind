# einstein_radius_jit_from reads slightly low and has a NaN gradient

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Themes:
- jax-gradient
Difficulty: medium
Autonomy: supervised
Priority: low
Status: formalised
Consequence: judge
Witness: for an SIE it agrees with einstein_radius_from to 1e-4 relative, and jax.grad with the automatic seed is finite and matches finite differences.
Review-minutes: 8
Unattended: ready
Lane: any
Blocked-by: PyAutoGalaxy#920
Filed: 2026-12-24

`einstein_radius_jit_from` computes the `effective_einstein_radius` latent under JAX. Two faults, both the same on `main`:

1. **It reads 0.04% to 0.5% low on every lens tried.** For an SIE it gives 1.4860 against 1.4905 from `einstein_radius_from`. From reading the code, its area sum seems to leave out the segment which closes the contour; no fix was tried.
2. **`jax.grad` is NaN with the automatic seed**, for the SIE, SIS and cored lenses tried.

Fixing the first changes stored latent values by up to 0.5%, so it needs a release note.

Source: cloud Growth run, 2026-12-24 (12 bugs); filed at the human's request.
