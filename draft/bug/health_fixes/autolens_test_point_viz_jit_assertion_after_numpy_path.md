# Update point_source modeling_visualization_jit.py for the NumPy visualization path

Type: bug
Target: health_fixes
Themes:
- ci-smoke
- point-source
- visualization
Difficulty: small
Autonomy: supervised
Priority: high
Status: formalised
Consequence: judge
Lane: any
Filed: 2026-12-12 (Heart board, Workspace Smoke cloud#48998392754)

## Finding

`autolens_workspace_test/scripts/point_source/visualization/modeling_visualization_jit.py` fails on current mains (reproduced locally 2026-12-12):

    AssertionError: expected jax.Array, got <class 'numpy.float64'>   (line 132)

## Cause (diagnosed)

PyAutoLens#919 (cluster usability phase 4d, task `cluster-visualization-hessians`, complete) deliberately changed `AnalysisPoint.fit_for_visualization` to build the `FitPointDataset` with `xp=np`, as `AnalysisWeak.fit_for_visualization` already does: about 0.3 s against about 9 s of eager JAX tracing on Pandora. The human chose this knowing it is not bit-identical. The PR's own "Not checked" note says image-plane point fits (this script uses `FitPositionsImagePairAll`) were not exercised.

The script's Part 1 premise is now false: it asserts that `fit_for_visualization` returns a JAX leaf and that a second call is much faster because the compiled function is cached. Part 2 (a live Nautilus quick-update writes `fit.png`) is still a valid contract.

## Decision needed (human)

- (a) **Recommended:** update the script to the new contract. Part 1 asserts a NumPy fit with a finite log likelihood that matches the JAX `fit_from` likelihood (parity), drop the compile-cache timing probe, keep Part 2, and rewrite the docstring to match.
- (b) Restore a JAX visualization path for image-plane point fits in the library. This reverses a deliberate, human-approved performance choice, so only if the JAX visualization contract is still wanted.

## Required work (option a)

1. Edit the script's assertions and docstring (workspace_test is a regression suite, not user-facing docs).
2. Check `autolens_workspace_test/scripts/point_source/**` and the `cluster/` siblings for the same `jnp.ndarray` assertion on `fit_for_visualization`.
3. Run the script and `pyauto-heart smoke` for autolens_test point_source.
