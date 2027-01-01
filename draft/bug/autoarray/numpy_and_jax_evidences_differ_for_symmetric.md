# NumPy and JAX evidences differ for symmetric Delaunay meshes without coincident points

Type: bug
Target: PyAutoArray
Repos:
- PyAutoArray
Themes:
- pixelization
- jax
Difficulty: medium
Autonomy: supervised
Priority: low
Status: formalised
Consequence: judge
Witness: for a centred `IsothermalSph` with theta = 1.2 and a 16 x 16 overlay mesh, NumPy and `jax.jit` give the same evidence to 1e-6 relative, or a note says why this is not worth a fix; ordinary meshes stay byte-identical.
Review-minutes: 5
Unattended: ready
Lane: any
Filed: 2026-12-29

If four mesh points lie on one circle, rounding decides along which diagonal Delaunay splits them. NumPy and `jax.jit` round differently, so they can build different triangles.

Measured on `main`, centred `IsothermalSph`, theta = 1.2, 16 x 16 overlay, no coincident points: a rounding difference of 2e-16 flips 13 of 398 triangles, and the evidences differ by 1.6 (`ConstantSplit`) and 3.6 (`AdaptSplit`).

The shift of 2026-12-29 fixed the case of coincident points only. No cheap fix was found for this one. It may belong with the research in `complete/2027/01/make-delaunay-smooth.md`. It needs an exactly symmetric lens, so an ordinary search should not meet it.

Source: cloud Growth shift of 2026-12-29.
