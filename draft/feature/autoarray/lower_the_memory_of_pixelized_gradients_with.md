# Lower the memory of pixelized gradients with an opt-in checkpoint

Type: feature
Target: PyAutoArray
Repos:
- PyAutoArray
Themes:
- jax
- pixelization
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: with the setting on, the peak memory of the HST RTU gradient is at most half of that without it, and the gradient is equal to 1e-10.
Review-minutes: 4
Unattended: ready
Lane: any

`jax.checkpoint` in `curvature_blocks_from` lowers the peak memory of the HST gradient from 7.5 GB to 3.1 GB on a CPU, and its time rises from 13-21 s to 28-36 s. For the Euclid group, the temporary memory of the compiled function goes from 8.4 GB to 2.7 GB. These were single runs on a busy machine.

It costs time, so it should be a setting that is off by default. On a GPU, where memory decides how many points fit in a batch, it may also be faster. Measure that on the A100 before recommending it.

Separate, and older: the gradient check of the HST case still fails in one direction (3.5e-4 at a step of 1e-6), with and without the kernel table.

Source: cloud Growth shift of 2026-12-29, PyAutoLabs/PyAutoArray#810.

<!-- formalised by the Intake (Conception) Agent on 2026-12-29 from file:/home/user/shift/mind/d.md -->
