- completed: 2026-12-28
- library-pr: https://github.com/PyAutoLabs/PyAutoArray/pull/800
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/670
- pending-release: PyAutoArray@https://github.com/PyAutoLabs/PyAutoArray/pull/800

Cloud Growth shift of 2026-12-27. Merged on the human's command in chat ("Prm all").

- **What changed:** a Delaunay mesh split into separate regions gives the right evidence. It raised a `LinAlgError` or gave a wrong one. The regions are joined by the shortest link between them.
- **Decision:** handled, not rejected, because finding the regions costs about 0.05% of a fit.
- **Checked:** split meshes agree with high-precision arithmetic to 1.3e-9 on NumPy and JAX. 832 ordinary one-source fits are bit-identical to `main`.
- **Known limit:** a source plane that collapses to a line without splitting can have evidence terms off by up to 0.12 at a coefficient of 1000 on NumPy.

## Original prompt

# A source mesh split into separate regions breaks the evidence

Type: bug
Target: PyAutoArray
Repos:
- PyAutoArray
Themes:
- pixelization
- regularization
Difficulty: medium
Autonomy: supervised
Priority: low
Memory: wiki/methods/concepts/autodiff-implicit-diff.md
Status: formalised
Filed: 2026-12-27
Consequence: judge
Witness: a mesh whose neighbour lists form two separate regions gives a finite `Adapt`, `AdaptPower` and `Constant` evidence that matches high-precision arithmetic to 1e-5; connected meshes are bit-identical.
Review-minutes: 10
Unattended: ready
Lane: any

The evidence calculation assumes that each source mesh is one connected region, so that its regularization matrix has one constant mode. If a mesh splits into two regions it has two. `Adapt` and `AdaptPower` then mostly raise `LinAlgError`, or give `-inf` or a wrong value with `slogdet`. Before PyAutoArray#792 nearly all of these cases were finite.

It is rare: 1 of 2,400 deliberately degenerate point sets gave such a mesh, a source plane collapsed almost to a line. The failures were measured by cutting neighbour lists by hand.

Pixels without any neighbours are already handled (`null_vector_from` and `constant_mode_blocks` in `autoarray/inversion/inversion/constant_mode.py`). The question is whether finding connected regions is worth its cost under JAX, or whether it is enough to reject such a mesh with a clear error.

Source: follow-up of the cloud Growth shift of 2026-12-27 (PyAutoMind#669).

<!-- formalised by the Intake (Conception) Agent on 2026-12-27 from file:/tmp/claude-0/s/169261710173/scratchpad/file/mesh_with_disconnected_regions_breaks_the_evidence.md -->
