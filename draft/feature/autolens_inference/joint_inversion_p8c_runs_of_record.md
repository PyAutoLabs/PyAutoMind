# Joint inversion phase 8c, second half: runs of record and the Insight entry

Type: feature
Target: autolens_inference
Repos:
- autolens_inference
- PyAutoInsight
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
Phase: 8c
Filed: 2026-12-23

The code half of phase 8c shipped as autolens_inference#94 (record: `complete/2026/12/joint-inversion-p8c.md`): the `multi_dataset/delaunay_joint_colour` chain (HST F814W and WFC3 F160W) and its test-mode pilots. No validation row exists.

Blocked until a tagged release contains PyAutoArray#778: in 2026.12.23.1, colour-regularized fits crash when plotting after a JAX fit. Validation rows pin a release.

Then:

1. Estimate the cost of a full chain on each route before writing submits. The coupled solve took 35.9 s a call in the 8b numba laptop pilot, so a full-length numba chain may not be affordable. If it is not, the human decides whether the numba route is dropped or shortened. The 8b rows (`draft/feature/autolens_profiling/joint_inversion_p8b_rows_of_record.md`) give the real timings.
2. Write the submits: JAX dense on an A100, and numba sparse on CPU (`--partition=ral` only) if step 1 allows it, two seeds each. Read `policy/hpc_ral.md` first.
3. Get the human's go for each packet before anything is submitted.
4. Commit the rows, then regenerate the exports in a second commit: they stamp the commit they describe.
5. Add the PyAutoInsight entry from the measured rows.

Not yet run at all: a full-length chain on any route, and the GPU route.
