# Line-of-sight shear fields with ray tracing

Type: feature
Target: PyAutoLens
Repos:
- PyAutoLens
Autonomy: supervised
Priority: high
Status: draft
Consequence: judge
Epic: effective-los-shear
Phase: 1
Witness: traced grids of both fields match independent matrix arithmetic to 1e-12 for an off-centre elliptical lens; the difference from full multi-plane ray tracing falls as the square of the shear; the minimal field with only shear_los is bit-identical to ExternalShear.
Lane: local-dev
Filed: 2026-12-16
Issue: https://github.com/PyAutoLabs/PyAutoLens/issues/927
Issued: 2026-12-16

`LineOfSightField` (one shear for each of the three sight lines) and `LineOfSightMinimalField` (the reduced model: two free parameters by default, five for Hogg's minimal model), passed through the existing `fields` input, in their own package `autolens/lens/line_of_sight/`, with a lens plane that holds one computing its own deflections (`plane.py`). The human approved this API in chat on 2026-12-16.

The exact line-of-sight matrix is A_od^T inv(A_ds) A_os. The parent prompt omits the transpose, which matters once A_od contains a rotation.

The human moved this from PyAutoGalaxy to PyAutoLens on 2026-12-16 (PyAutoGalaxy#859 closed unmerged).

## Seam

Slice 1 of 3 of `draft/feature/autolens/effective_los_shear.md` (epic `effective-los-shear`): owns PyAutoLens; first, nothing before it; before slice 2.
