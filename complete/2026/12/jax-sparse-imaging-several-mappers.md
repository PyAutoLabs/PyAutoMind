- completed: 2026-12-28
- library-pr: https://github.com/PyAutoLabs/PyAutoArray/pull/800
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/670
- pending-release: PyAutoArray@https://github.com/PyAutoLabs/PyAutoArray/pull/800

Cloud Growth shift of 2026-12-27. Merged on the human's command in chat ("Prm all").

- **What changed:** the JAX sparse imaging operator fits two or more mappers. It raised an error. It agrees with the ordinary route to 4.2e-8.
- **Already worked:** the interferometer sparse route.

## Original prompt

# JAX sparse imaging operator fails with two sources

Type: bug
Target: PyAutoArray
Repos:
- PyAutoArray
Themes:
- inversion
- jax
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Filed: 2026-12-27
Consequence: judge
Witness: two pixelized sources with `Imaging.apply_sparse_operator()` and `xp=jnp` give the evidence of the dense route to 1e-6, for one and two sources and with a linear light profile.
Review-minutes: 8
Unattended: ready
Lane: any

`Imaging.apply_sparse_operator()` with two mappers and `xp=jnp` raises `TypeError: JAX arrays are immutable`. `_curvature_matrix_multi_mapper` in `autoarray/inversion/inversion/imaging/sparse.py` assigns into a JAX array in place.

Reproduced on `main` on 2026-12-27 with an `al.FitImaging` of two `RectangularUniform` sources on the 7 x 7 test dataset. The dense route works on the same fit. One mapper was reported to work. The default settings did not take this route in the runs of the shift, so users only meet it if they call `apply_sparse_operator()` themselves.

The interferometer sparse route with two sources and JAX was not run. Check it too.

Source: follow-up of the cloud Growth shift of 2026-12-27 (PyAutoMind#669).

<!-- formalised by the Intake (Conception) Agent on 2026-12-27 from file:/tmp/claude-0/s/169261710173/scratchpad/file/jax_sparse_imaging_operator_fails_with_two_sources.md -->
