- completed: 2026-12-29
- workspace-pr: https://github.com/PyAutoLabs/autolens_assistant/pull/219
- workspace-pr: https://github.com/PyAutoLabs/autogalaxy_assistant/pull/55
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/675

Cloud Growth shift of 2026-12-29. Merged on the human's command in chat ("A intake issue for it then prm").

- **What changed:** The mass profile pages of both assistants teach the split halo API.

## Original prompt

# Assistant mass-profile pages

Type: docs
Target: autolens_assistant
Repos:
- autolens_assistant
- autogalaxy_assistant
Difficulty: small
Autonomy: supervised
Priority: high
Status: draft
Epic: stars-gnfw-lens-model-in-the-mass-s5-user-facing-migration
Phase: 3
Witness: `grep` finds no combination class in either assistant's skills or wiki outside a backwards-compatibility note, and each assistant's own checks pass.
Lane: any
Filed: 2026-12-18

Move the mass profile pages of autolens_assistant and autogalaxy_assistant to the split halo API, naming the old classes only as backwards-compatible aliases.

## Seam

Slice 3 of 4 of `draft/feature/autogalaxy/stars_gnfw_lens_model_in_the_mass_s5_user_facing_migration.md` (epic `stars-gnfw-lens-model-in-the-mass-s5-user-facing-migration`): owns autolens_assistant, autogalaxy_assistant; after slice 2 (HowToLens tutorials); before slice 4 (autolens_workspace_test keeps the old and gains the new). One unattended run; reviewed against its own witness; revertible on its own PR(s).
