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

Blocked until a tagged release contains PyAutoArray#778: in 2026.12.23.1, colour-regularized fits crash when plotting after a JAX fit. Campaign rows pin a release.

Then:

1. Write the campaign submits for the runtime and breakdown scripts (JAX on GPU, numba sparse on CPU; CPU arrays on `--partition=ral` only), including both run variants: two exposures per band, and no colour regularization. Read `policy/hpc_ral.md` first.
2. Get the human's go for each packet before anything is submitted.
3. Commit the rows and rebuild the catalogue and dashboard.
4. Add the PyAutoPulse designations from the measured rows.

The rows decide whether to speed up the coupled solve. On a busy laptop with numba and 2,680 parameters it took 35.9 s against 4.3 s for independent bands, of which 32.6 s was the positive-only reconstruction. That points at the solver, not at a block-tridiagonal factorization.

Not yet run at all: the GPU route, the JAX sparse route and a complete numba runtime row.

Can share a session with the 4b rows (`draft/feature/autolens_profiling/joint_inversion_p4b_rows_of_record.md`).
