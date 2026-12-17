## los-shear-matched-mocks
- issue: https://github.com/PyAutoLabs/autolens_workspace_test/issues/394
- completed: 2026-12-17
- workspace-pr: https://github.com/PyAutoLabs/autolens_workspace_test/pull/395
- summary: |
    Merged on the human's command in chat; CI was green on Python 3.12 and 3.13. Slice 3, the last, of the line-of-sight shear model: `scripts/imaging/line_of_sight_shear.py` in autolens_workspace_test fits images with known line-of-sight shears and compares the result with full multi-plane ray tracing. It is in the smoke list and takes about a minute.
    Result: the five-parameter field recovers the exact reduced shear to 4e-5, against statistical errors of about 3e-4, and zero for both controls. With only `shear_los` the likelihood equals that of `ExternalShear`. A foreground shear of 0.015 moves the ellipticity of a two-parameter fit by 0.044; holding `shear_od` at its true value removes this.
    Changed from the prompt, with the human's approval: the witness asked for the predicted gamma_LOS to be recovered within the errors. A fit measures the reduced shear along the bent light path, which differs from the first-order prediction by more than the errors, so the test compares with the exact value.
    Found: the `MassSheetFrame` docs leave out a term when a foreground shear is fitted too. The script derives and tests the full relation.
    Migration recipe: `wiki/project/2026-12-17-los-shear-library-migration.md` in the Science project galaxy_sightlines. Nothing has to move for correctness. The human decided that internal_shear keeps a plain external shear for now.
    Limits: one noise seed; the frame was tested with an isothermal lens only.
    Next: `draft/feature/autolens/effective_los_shear_bent_light_path.md`.

## Original prompt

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
