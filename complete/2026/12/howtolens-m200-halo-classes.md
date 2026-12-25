- completed: 2026-12-25
- workspace-pr: https://github.com/PyAutoLabs/HowToLens/pull/145 (merged cff313007b)
- approved: merged on the human's message in chat, "yes prm on all"
- shift: cloud Growth run, https://github.com/PyAutoLabs/PyAutoMind/issues/665
- summary: the cluster tutorial and its simulator use `NFWM200Sph`; the halo is identical. HowToLens now needs library version 2026.12.18.1 or later.
- witness: met.

## Original prompt

# HowToLens tutorials

Type: docs
Target: HowToLens
Repos:
- HowToLens
Difficulty: small
Autonomy: supervised
Priority: high
Status: draft
Epic: stars-gnfw-lens-model-in-the-mass-s5-user-facing-migration
Phase: 2
Witness: `grep` finds no combination class in HowToLens, and the changed tutorials pass smoke.
Lane: any
Filed: 2026-12-18

The same change in HowToLens's 2 scripts and their notebooks, after the same release.

## Seam

Slice 2 of 4 of `draft/feature/autogalaxy/stars_gnfw_lens_model_in_the_mass_s5_user_facing_migration.md` (epic `stars-gnfw-lens-model-in-the-mass-s5-user-facing-migration`): owns HowToLens; after slice 1 (autolens_workspace scripts and notebooks); before slice 3 (Assistant mass-profile pages); needs slice(s) 1 merged first. One unattended run; reviewed against its own witness; revertible on its own PR(s).
