# Workspace configs have an MGE setting which is no longer read

Type: docs
Target: autolens_workspace
Repos:
- PyAutoArray
- autolens_workspace
- autolens_workspace_test
- workspaces
Difficulty: too-large
Autonomy: supervised
Priority: normal
Memory: wiki/methods/concepts/autodiff-implicit-diff.md
Status: formalised
Consequence: judge
Review-minutes: 14
Unattended: needs-slicing
Lane: any

# Workspace configs have an MGE setting which is no longer read

PyAutoArray no longer reads `inversion: no_regularization_add_to_curvature_diag_value` from `config/general.yaml`. It
reads `no_regularization_add_to_curvature_diag_fraction` (1.0e-11), which defaults to the packaged value if a config does
not have it. A config with the old key does no harm, but a user who edits it changes nothing, with no message.

- Replace the key and its comment in `config/general.yaml` of the workspaces, the HowTo repositories and the assistants
  which have it. autolens_workspace_test is done already.
- Check the text of the guides for the fixed 1e-3 or 1e-8.
- In autolens_workspace_test `scripts/interferometer/jax_likelihood/delaunay_mge.py`, the last comment says that the
  NUFFT and DFT likelihoods differ because of amplified rounding error. The NUFFT analysis is made without the
  `Settings` of the DFT one, so it uses another solver, which is the likely cause. Give both the same settings, and
  tighten the tolerance if they then agree.

Only after the PyAutoArray change (PyAutoArray#803, merged on 2026-12-28) is released.

Target: autolens_workspace

<!-- formalised by the Intake (Conception) Agent on 2026-12-28 from file:/tmp/claude-0/s/430080212897/scratchpad/p2.md -->
