- completed: 2026-12-30
- library-pr: https://github.com/PyAutoLabs/PyAutoArray/pull/810
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/677
- pending-release: PyAutoArray@https://github.com/PyAutoLabs/PyAutoArray/pull/810

Cloud Growth shift of 2026-12-29. Merged on the human's command in chat ("Merge last night prs").

- **What changed:** The kernel sum of RTU meshes is interpolated from a table: 5 to 17 times faster on one CPU core.
- **Note:** Not run on a GPU.

## Original prompt

# Faster kernel sum for the RTU rectangular mesh

Type: feature
Target: autoarray
Repos:
- PyAutoArray
- autolens_profiling
Themes:
- pixelization
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: the RTU group likelihood on one CPU core is at least 3 times faster, in paired runs, with the log likelihood within 1e-6 and the gradient check still passing at both points.
Review-minutes: 8
Unattended: ready
Lane: any
Filed: 2026-12-28

`RectangularRTUAdaptImage` passes the gradient check where the default ranked mesh fails (one lens and, since this shift, the Euclid group). It is slow: one group likelihood takes about 104 s on one CPU core, against 7 s with the ranked mesh. Nearly all of that is the kernel sum over 17,692 rays.

Taking the same sum at 2,048 evenly spaced places per axis, with a smooth cubic in between, takes 10 to 13 s. The log likelihood at the group's first point agrees with the library to 2e-9. A unit test holds the table to 1e-9. The code is in `scripts/misc/gradient/rank_parts.py` (`kernel`).

**These times are rough,** from a busy machine and not from paired runs. The agreement was checked at one point of one cell. Test HST, the exact truth, NumPy and a GPU before proposing it.

A second lead from the same runs: the gradient of the group cell needs 8 GB, about 6 GB of it the stored blocks of the sparse curvature matrix (`curvature_blocks_from`). `jax.checkpoint` on the loop body brought the process to 5.3 GB. Its cost in time was not measured.

Source: cloud Adaptation shift, 2026-12-28 (PyAutoLabs/autolens_profiling#602). Note: `wiki/research/adaptation_gradient_rectangular_several_galaxies.md`.
