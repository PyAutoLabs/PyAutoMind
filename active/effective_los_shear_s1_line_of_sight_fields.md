# Line-of-sight shear fields

Type: feature
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Autonomy: supervised
Priority: high
Status: draft
Consequence: judge
Epic: effective-los-shear
Phase: 1
Witness: plane deflections of both fields match independent matrix arithmetic to 1e-12 for an off-centre elliptical lens, and the minimal field with only shear_los is bit-identical to ExternalShear.
Lane: local-dev
Filed: 2026-12-16
Issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/857
Issued: 2026-12-16

`LineOfSightField` (one shear for each of the three sight lines) and `LineOfSightMinimalField` (the reduced model: two free parameters by default, five for Hogg's minimal model), passed through the existing `fields` input, with the tidal-matrix maths in `autogalaxy/util/line_of_sight.py`. The human approved this API in chat on 2026-12-16.

The exact line-of-sight matrix is A_od^T inv(A_ds) A_os. The parent prompt omits the transpose, which matters once A_od contains a rotation.

## Seam

Slice 1 of 3 of `draft/feature/autolens/effective_los_shear.md` (epic `effective-los-shear`): owns PyAutoGalaxy; first, nothing before it; before slice 2.
