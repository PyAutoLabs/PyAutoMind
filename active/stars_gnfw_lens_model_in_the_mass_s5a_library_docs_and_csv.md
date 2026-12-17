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
