## halo-split-api-docs
- issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/883
- completed: 2026-12-17
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/885
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/938
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/885
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/938
- summary: part 1 of slice 5 of stars-gnfw-lens-model-in-the-mass. The docstring of each of the 18 relation and virial-mass classes names the M200 class which gives the same halo, and the API pages list the M200 classes first. A cluster CSV file stores a mass-concentration relation as `Ludlow16(scatter_sigma=0.7)` and reads it back (it was written as `<... object at 0x...>`). No deprecation warning.
- witness: passed. A halo with a default, numerical, Ludlow16 or Duffy08 concentration reads back from a CSV file as the same halo, and a test shows that the class named in each docstring gives the same halo to 1e-8.
- gotchas: `test__potential_2d_from__zero_at_centre_and_basis_is_fast` (30 s limit) has failed twice while two suites ran at once; it takes about 22 s alone.
- next: parts 2 (workspaces) and 3 (assistants) after the release, as planned in draft/feature/autogalaxy/stars_gnfw_lens_model_in_the_mass_s5_user_facing_migration.md.

## Original prompt

# Point the old halo classes to the M200 classes, and save relations in CSV files

Type: docs
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
- PyAutoLens
Autonomy: supervised
Priority: high
Status: active
Epic: stars-gnfw-lens-model-in-the-mass
Phase: 5a
Witness: a cluster CSV with a Ludlow16 or Duffy08 concentration reads back as the same halo, and a test shows that the docstring of every relation and virial-mass class names the M200 class which gives the same halo.
Filed: 2026-12-17
Issued: 2026-12-17

Part 1 of slice 5 (the library part, which can go in the same release as slice 3). Approved by the human on 2026-12-17, with documentation only and no deprecation warning.

- `galaxy_models_to_csv` writes a concentration relation as `<... Duffy08 object at 0x...>`, which cannot be read back. Write it in a readable form and read it back.
- The docstring of each old class names its replacement. The API pages list the new classes first. The old classes keep working.
- Parts 2 (workspaces) and 3 (assistants) stay in the slice 5 prompt and wait for the release.
