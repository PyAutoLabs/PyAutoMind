# The sma dataset of autolens_profiling contains no signal

Type: bug
Target: autolens_profiling
Repos:
- autolens_profiling
Themes:
- interferometer
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: the sma dataset has a total signal-to-noise above 50, its committed references are regenerated, and the property and gradient checks that use it are run again.
Review-minutes: 6
Unattended: ready
Lane: any
Filed: 2026-12-28

The simulated `sma` source has a total signal-to-noise of **0.33** over its 190 visibilities, because the noise is 1000 per visibility. The `alma` dataset has 126.

So a check on `sma` says very little: a likelihood that ignores its model is smooth and repeatable. Over 256 prior draws the Gaussian-light log likelihood changes by only 1.3. Accuracy checks and gradient checks on this dataset are affected. Run times are too, in part (corrected 2026-12-28): with a signal, the numba Delaunay likelihood takes 60% to 75% longer on one CPU core, because its positive-only solve does more work. The rectangular one is unchanged.

A noise of 2.6 per visibility gives a signal-to-noise of 126. `scripts/misc/hazards/interferometer_noise.py --noise-sigma 2.6` does this for one run, without changing the dataset.

**Decided by the human, 2026-12-28: yes.** The change, its new CPU reference values and two repeated gradient checks are on PyAutoLabs/autolens_profiling#602. **Left after that merges:** the committed `sma` rows, parity witnesses and gradient records, which come from RAL and the A100, still have the old noise. As filed: change `noise_sigma` in `simulators/interferometer.py`, regenerate what depends on it, and say in the notes which older results used the noisy version.

Source: cloud Adaptation shift, 2026-12-28 (PyAutoLabs/autolens_profiling#602). Note: `wiki/research/adaptation_interferometer_properties.md`.
