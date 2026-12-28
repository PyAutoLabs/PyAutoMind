# The hazard scan of autolens_profiling stops with an error, and lists two…

Type: bug
Target: autolens_profiling
Repos:
- PyAutoArray
- autolens_profiling
Difficulty: large
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Review-minutes: 14
Unattended: ready
Lane: any

# The hazard scan of autolens_profiling stops with an error, and lists two hazards which are fixed

`python scripts/misc/hazards/scan.py --check` stops with `ValueError: epsilon must be positive`, raised in
`hazards/_measure.py` from `checks/saturation.py`. With `--subject likelihood` it reports the new finding
`likelihood.prior_support.prior-exit-non-finite`. Both happen on main, before the change below.

PyAutoArray now adds a fraction of the curvature matrix's own scale to its diagonal instead of a fixed 1e-3. So the
findings `likelihood.imaging-pixelization.absolute-conditioning-floors` and `matrix.curvature.absolute-diagonal-floor`
are resolved, but the table in `scripts/misc/hazards/README.md`, the registry and `results/misc/hazards/` still list
them.

- Fix the error in the saturation check.
- Inspect the prior-exit finding, then accept or fix it.
- Regenerate the index and the README, so the two fixed hazards are gone.
- `checks/likelihood_conditioning.py` returns early without a fixed value, so it no longer measures the fixed 1e-8 of the
  regularization matrix. Keep that measurement.
- `scripts/misc/numba_interferometer/test_parity.py` has three failing preload tests, on main as well
  (`test_preload_via_numba_matches_modern_np_builder`, `test_preload_via_nufft_matches_modern_np_builder`,
  `test_control_wrong_nufft_sign_fails_the_preload_pin`). No workflow runs them.

Target: autolens_profiling

<!-- formalised by the Intake (Conception) Agent on 2026-12-28 from file:/tmp/claude-0/s/430080212897/scratchpad/p1.md -->
