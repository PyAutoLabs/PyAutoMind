- completed: 2026-12-29
- library-pr: https://github.com/PyAutoLabs/PyAutoArray/pull/808
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/675
- pending-release: PyAutoArray@https://github.com/PyAutoLabs/PyAutoArray/pull/808

Cloud Growth shift of 2026-12-29. Merged on the human's command in chat ("A intake issue for it then prm").

- **What changed:** Data outside a Delaunay mesh map only to points in the triangulation, so NumPy and JAX agree if mesh points coincide.
- **Note:** Perfectly symmetric meshes still differ: `draft/bug/autoarray/numpy_and_jax_evidences_differ_for_symmetric.md`.

## Original prompt

# NumPy and JAX evidences differ if two mesh points coincide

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
Memory: wiki/methods/concepts/autodiff-implicit-diff.md
Status: formalised
Consequence: judge
Witness: for a source mesh with two coincident points, the NumPy and JAX evidences agree to 1e-6 relative, or both reject the mesh.
Review-minutes: 5
Unattended: ready
Lane: any

If two Delaunay mesh points coincide in the source plane, NumPy and JAX pick different members of the pair. The mapping matrix then differs, and the evidences can differ by hundreds.

It needs an exactly symmetric lens, for example a centred `IsothermalSph` with a symmetric image mesh. An off-centre SIE has no coincident points and agrees. A normal search should not meet it, but a test or a comparison of NumPy with JAX can.

Source: cloud Growth shift of 2026-12-27 (PyAutoMind#670).

<!-- formalised by the Intake (Conception) Agent on 2026-12-28 from file:/tmp/claude-0/s/430080212897/scratchpad/file2/coincident.md -->
