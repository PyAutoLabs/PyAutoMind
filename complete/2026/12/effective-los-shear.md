## effective-los-shear
- issue: https://github.com/PyAutoLabs/PyAutoLens/issues/927
- completed: 2026-12-16
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/929
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/929
- summary: |
    Merged d76bbafc on the human's command in chat; CI was green. Slice 1 of the line-of-sight shear model of Fleury, Larena & Uzan (2021) and Hogg et al. (arXiv:2501.16292): `al.LineOfSightField` (three sight-line shears) and `al.LineOfSightMinimalField` (reduced model, two parameters by default, five for Hogg's), passed through `Tracer(fields=...)`.
    The code is in `autolens/lens/line_of_sight/`; a lens plane holding such a field computes its own deflections. First built in PyAutoGalaxy (PyAutoGalaxy#859, closed unmerged), then moved and slimmed on the human's direction. Needed PyAutoGalaxy#865 first.
    Suite on the merged mains: 1431 passed, 1 xfailed. All 42 selected smoke scripts passed over two runs.
    Next: slices 2 (distance ratios, predicted shears from perturbers) and 3 (workspace_test mocks and migration recipe). Follow-ups filed: `draft/feature/autolens/effective_los_shear_weak_lensing_minimal_frame.md`, `draft/bug/autogalaxy/einstein_radius_sums_spurious_multi_plane_loops.md`.
    Trap: CI clones a same-named branch of each dependency. The branch left over from PyAutoGalaxy#859 made PyAutoLens#929's CI test old code until it was deleted.

## Original prompt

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
