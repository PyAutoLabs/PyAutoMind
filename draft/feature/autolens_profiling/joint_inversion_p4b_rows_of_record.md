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

The submits are drafted for release 2026.12.25.1 in autolens_profiling#590, and nothing is submitted. Submit only once that PR is merged:

- CPU (`ral`): `hpc/batch_cpu/submit_campaign_delaunay_joint_ral_cpu_euclid_fp64`, 4 runs
- A100: `hpc/batch_gpu/submit_campaign_delaunay_joint_a100_euclid_fp64`, 4 runs

RAL needs a private checkout of the libraries at that release, with jax 0.12 or later. The time limits are guesses sized from CPU pilots, so check them against the first run of each packet.

Then:

1. Get the human's go for each packet before anything is submitted. Read `policy/hpc_ral.md` first.
2. Commit the rows and rebuild the catalogue and dashboard.
3. Replace the provisional holds in `catalogue/designation_holds.json` (marked `unmeasured`) and add the PyAutoPulse designations from the measured rows.

CPU pilots on a 4-core cloud machine (`results/misc/likelihood_breakdown/multi_dataset_joint_cloud_cpu_2026_12_26/` in autolens_profiling, not reference timings): numba 1.42 s per call, JAX sparse 2.90 s.

Not yet run at all: the GPU routes.
