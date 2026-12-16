# Move user-facing code to the split halo API

Type: docs
Target: autolens_workspace
Repos:
- autolens_workspace
- autolens_workspace_test
- HowToLens
- autolens_assistant
- PyAutoGalaxy
- PyAutoLens
Autonomy: supervised
Priority: high
Status: draft
Epic: stars-gnfw-lens-model-in-the-mass
Phase: 5
Witness: no user-facing script or docs page uses a combination class outside a page on backwards compatibility, and the changed scripts pass smoke.
Lane: any
Filed: 2026-12-16

The human, 2026-12-16: "do keep the existing classes for user BC but for workspaces, docs, examples, etc, use the new API throughout so people use that and we can phase it out."

Slice 3 gives one halo class per shape, taking a concentration component. Use it in every workspace script, tutorial, docs page and assistant page in place of the combination classes (`NFWMCRLudlowSph` and the rest of `*MCR*`, `*VirialMass*`).

Uses in Python files on 2026-12-16 (notebooks, markdown and config not counted): autolens_workspace about 87, mostly `NFWMCRLudlowSph` (56) and `NFWMCRLudlow` (13); autolens_workspace_test 27; HowToLens 6. Also autolens_workspace_developer 12, autolens_profiling about 70, autolens_inference 4: decide in the plan whether these move, since their results are compared across versions.

- The old classes stay importable and unchanged. Their docstrings and API pages name the replacement.
- Keep regression coverage of the old classes in the test suites; do not convert those tests away.
- Not decided: a deprecation warning, and when the classes are removed. Ask the human.

## Seam

Slice 5 of 5 of `draft/feature/autogalaxy/stars_gnfw_lens_model_in_the_mass.md` (epic `stars-gnfw-lens-model-in-the-mass`); last; needs slice(s) 3 merged and released first.
