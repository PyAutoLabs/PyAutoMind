# autolens_workspace_test smoke repins: interferometer uv convention + point viz NumPy contract

Type: bug
Target: health_fixes
Themes:
- ci-smoke
- interferometer
Difficulty: small
Autonomy: supervised
Priority: high
Status: formalised
Consequence: judge
Lane: any
Filed: 2026-12-12 (Heart board, Workspace Smoke cloud#48998392754)
Issued: 2026-12-12
Issue: https://github.com/PyAutoLabs/autolens_workspace_test/issues/387

## Finding

Heart: workspace validation not passing. Two autolens_workspace_test scripts fail on current mains (reproduced locally 2026-12-12):

- `scripts/interferometer/jax_likelihood/rectangular_dspl.py` — JAX vmap likelihood −3151.6979 against the pin −3152.02922491 (rtol fail, line 229).
- `scripts/interferometer/nufft.py` — `assert ... < 1e-9, "nufftax should match TransformerDFT to ~1e-9 relative on 128x128"` (line ~362) fails.

## Cause (diagnosed)

PyAutoArray#736 (task `interferometer-uv-sign-convention`, PyAutoArray#735) adopted the MeasurementSet uv convention: v is negated in every transform kernel (`transformer.py`, `transformer_util.py`, `inversion_interferometer_util.py`). The task repinned the PyAutoArray/PyAutoGalaxy/PyAutoLens unit tests and opened autolens_workspace#742 and autogalaxy_workspace#292, but changed nothing in autolens_workspace_test. The earlier smoke (12-11 19:10) ran before #736 merged (20:35), so these were masked until cloud#48998392754.

- `nufft.py` builds its own reference with a local `visibilities_via_nufftax(image, uv_wavelengths, pixel_scales)` helper that still uses the old +v sign, while `TransformerDFT` now uses −v. The script helper must adopt the library convention.
- `rectangular_dspl.py`: the likelihood changes because the visibilities' sign convention changed; repin to the new value. Check every other pin in the script and in sibling `scripts/interferometer/**` scripts (they passed in CI; confirm they are convention-independent rather than lucky).

## Required work

1. Fix the `nufft.py` helper's v sign to match the library (keep the 1e-9 parity assertion; do not loosen it).
2. Repin `rectangular_dspl.py` with a comment naming PyAutoArray#736 and the old value, as the hilbert_snr repin (autolens_workspace_test#386) did.
3. Run both scripts, plus `pyauto-heart smoke` for autolens_test interferometer.
4. Coordinate with the active task `interferometer-uv-sign-convention`: its libraries are `pending-release` with `release-gate:` PyAutoArray/PyAutoGalaxy/PyAutoLens, so this fix should land before that release. It may be shipped as that task's workspace_test leg instead of a new task.

## Not in scope

No library change: the library convention is correct and deliberate (PyAutoArray#735, community discussion #47).

---

# Part 2 (folded in 2026-12-12, same task, autolens_workspace_test#387): point viz NumPy contract

Human chose option (a) on 2026-12-12.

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
