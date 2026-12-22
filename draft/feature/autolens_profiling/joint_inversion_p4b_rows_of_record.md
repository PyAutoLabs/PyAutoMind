# Joint inversion phase 4b, second half: rows of record and the Pulse designations

Type: feature
Target: autolens_profiling
Repos:
- autolens_profiling
- PyAutoPulse
Themes:
- multi-band
- pixelization
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Unattended: no
Lane: ral
Epic: joint-inversion
Phase: 4b
Filed: 2026-12-22

The code half of phase 4b shipped as autolens_profiling#569 (record: `complete/2026/12/joint-inversion-p4b.md`): the `multi_dataset/delaunay_joint` cell, its scripts and laptop pilots. No row of record exists.

Blocked until a tagged release of PyAutoArray, PyAutoGalaxy and PyAutoLens contains joint fits, because campaign rows pin a release.

Then:

1. Write the campaign submits for the runtime and breakdown scripts (JAX on GPU, numba sparse on CPU; CPU arrays on `--partition=ral` only). Read `policy/hpc_ral.md` first.
2. Get the human's go for each packet before anything is submitted.
3. Commit the rows and rebuild the catalogue and dashboard.
4. Add the PyAutoPulse designations from the measured rows.

Not yet run at all: the GPU route and the JAX sparse route.
