# Joint inversion phase 8b, second half: rows of record and the Pulse designations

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
Phase: 8b
Filed: 2026-12-23

The code half of phase 8b shipped as autolens_profiling#575 (record: `complete/2026/12/joint-inversion-p8b.md`): the `multi_dataset/delaunay_joint_colour/hst_f160w` cell, its scripts and laptop pilots. No row of record exists.

The runs cover colour regularization, no colour regularization, and two exposures per band. The submits are drafted for release 2026.12.25.1 in autolens_profiling#590 (merged 2026-12-27), and nothing is submitted:

- CPU (`ral`): `hpc/batch_cpu/submit_campaign_delaunay_joint_colour_ral_cpu_hst_f160w_fp64`, 10 runs
- A100: `hpc/batch_gpu/submit_campaign_delaunay_joint_colour_a100_hst_f160w_fp64`, 10 runs

RAL needs a private checkout of the libraries at that release, with jax 0.12 or later. The time limits are guesses sized from CPU pilots, so check them against the first run of each packet.

Then:

1. Get the human's go for each packet before anything is submitted. Read `policy/hpc_ral.md` first.
2. Commit the rows and rebuild the catalogue and dashboard.
3. Replace the provisional holds in `catalogue/designation_holds.json` (marked `unmeasured`) and add the PyAutoPulse designations from the measured rows.

The rows decide whether to speed up the coupled solve. On a busy laptop with numba and 2,680 parameters it took 35.9 s against 4.3 s for independent bands, of which 32.6 s was the positive-only reconstruction. That points at the solver, not at a block-tridiagonal factorization. Since then PyAutoArray#813 and #815 sped up both for numba (`complete/2027/01/joint-colour-bands-chain-solver.md`), so numba rows need a release which holds them.

CPU pilots on a 4-core cloud machine (`results/misc/likelihood_breakdown/multi_dataset_joint_cloud_cpu_2026_12_26/` in autolens_profiling, not reference timings): numba 8.49 s per call with colour regularization and 2.21 s without; JAX sparse 10.84 s and 2.73 s. The joint solve alone takes 7.72 s against 1.18 s in numba, of which 7.12 s is the positive-only reconstruction.

Not yet run at all: the GPU routes.

Can share a session with the 4b rows (`draft/feature/autolens_profiling/joint_inversion_p4b_rows_of_record.md`).
