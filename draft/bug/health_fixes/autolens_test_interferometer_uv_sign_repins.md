# Repin autolens_workspace_test interferometer scripts to the MeasurementSet uv convention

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
