- completed: 2026-12-25
- workspace-pr: https://github.com/PyAutoLabs/autolens_workspace/pull/772 (merged 06932ff156)
- approved: merged on the human's message in chat, "yes prm on all"
- shift: cloud Growth run, https://github.com/PyAutoLabs/PyAutoMind/issues/665
- summary: 28 scripts and their notebooks use the M200 halo classes; the halos are identical. The workspace now needs library version 2026.12.18.1 or later.
- witness: met: no old class is left outside the prior configs, and the smoke list passes. The changed notebooks were not executed.

## Original prompt

# autolens_workspace scripts and notebooks

Type: docs
Target: autolens_workspace
Repos:
- autolens_workspace
Difficulty: medium
Autonomy: supervised
Priority: high
Status: draft
Epic: stars-gnfw-lens-model-in-the-mass-s5-user-facing-migration
Phase: 1
Witness: `grep` finds no combination class in autolens_workspace scripts, notebooks or config outside a backwards-compatibility page, and the changed scripts pass smoke.
Lane: any
Filed: 2026-12-18

Replace the combination halo classes (`NFWMCRLudlowSph` → `NFWM200Sph`, the other `*MCR*` and `*VirialMass*`) in autolens_workspace's 27 scripts and their notebooks, `dataset/cluster/a2744/mass.csv` and its `prep.py`, and rewrite the profiles guide. A free scatter uses `c200=af.Model(al.mp.Ludlow16)`. Ship only after the release carrying slice 3 and the halo-split docs.

## Seam

Slice 1 of 4 of `draft/feature/autogalaxy/stars_gnfw_lens_model_in_the_mass_s5_user_facing_migration.md` (epic `stars-gnfw-lens-model-in-the-mass-s5-user-facing-migration`): owns autolens_workspace; first — nothing before it; before slice 2 (HowToLens tutorials). One unattended run; reviewed against its own witness; revertible on its own PR(s).
