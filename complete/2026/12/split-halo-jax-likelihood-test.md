- completed: 2026-12-29
- workspace-pr: https://github.com/PyAutoLabs/autolens_workspace_test/pull/412
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/675

Cloud Growth shift of 2026-12-29. Merged on the human's command in chat ("A intake issue for it then prm").

- **What changed:** New `scripts/imaging/jax_likelihood/m200_halo.py`. No case of an old class was removed.

## Original prompt

# autolens_workspace_test keeps the old and gains the new

Type: docs
Target: autolens_workspace_test
Repos:
- autolens_workspace_test
Difficulty: small
Autonomy: supervised
Priority: high
Status: draft
Epic: stars-gnfw-lens-model-in-the-mass-s5-user-facing-migration
Phase: 4
Witness: the new script passes smoke and asserts the split-API and old-class likelihoods agree to 1e-8; no old-class case was removed.
Lane: any
Filed: 2026-12-18

Keep every old-class case and add a case that fits with the split API (`NFWM200Sph` with a `Ludlow16` concentration) and matches the old class's likelihood.

## Seam

Slice 4 of 4 of `draft/feature/autogalaxy/stars_gnfw_lens_model_in_the_mass_s5_user_facing_migration.md` (epic `stars-gnfw-lens-model-in-the-mass-s5-user-facing-migration`): owns autolens_workspace_test; after slice 3 (Assistant mass-profile pages); last. One unattended run; reviewed against its own witness; revertible on its own PR(s).
