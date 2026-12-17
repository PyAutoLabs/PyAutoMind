# Matched mocks, a fit and the migration recipe

Type: feature
Target: autolens_workspace_test
Repos:
- autolens_workspace_test
Autonomy: supervised
Priority: high
Status: draft
Consequence: judge
Epic: effective-los-shear
Phase: 3
Witness: a fit to a simulated image with known line-of-sight shears recovers gamma_LOS within its errors, and a zero line-of-sight control recovers zero.
Lane: local-dev
Filed: 2026-12-16
Issue: https://github.com/PyAutoLabs/autolens_workspace_test/issues/394
Issued: 2026-12-17

Matched mocks with ordinary shear, effective shear and fixed nonzero foreground, using the same mapping to simulate and to fit, with full multi-plane ray tracing as the independent truth. Then the migration recipe for the Science projects `galaxy_sightlines` and `internal_shear`, including zero line-of-sight controls.

The stars + gNFW frame has shipped (`complete/2026/12/mass-sheet-frame.md`), so the round trip with it no longer waits.

## Seam

Slice 3 of 3 of `draft/feature/autolens/effective_los_shear.md` (epic `effective-los-shear`): owns autolens_workspace_test; after slice 2 has merged; last.
