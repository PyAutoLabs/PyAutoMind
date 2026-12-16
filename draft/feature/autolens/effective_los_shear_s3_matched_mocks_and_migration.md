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

Matched mocks with ordinary shear, effective shear and fixed nonzero foreground, using the same mapping to simulate and to fit, with full multi-plane ray tracing as the independent truth. Then the migration recipe for the Science projects `galaxy_sightlines` and `internal_shear`, including zero line-of-sight controls.

The round trip with the stars + gNFW frame waits for `draft/feature/autogalaxy/stars_gnfw_lens_model_in_the_mass_s2_the_mass_sheet_frame.md`.

## Seam

Slice 3 of 3 of `draft/feature/autolens/effective_los_shear.md` (epic `effective-los-shear`): owns autolens_workspace_test; after slice 2 has merged; last.
