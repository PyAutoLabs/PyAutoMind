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

So a check on `sma` says very little: a likelihood that ignores its model is smooth and repeatable. Over 256 prior draws the Gaussian-light log likelihood changes by only 1.3. Run times are not affected, but accuracy checks are, and so are the gradient checks on this dataset.

A noise of 2.6 per visibility gives a signal-to-noise of 126. `scripts/misc/hazards/interferometer_noise.py --noise-sigma 2.6` does this for one run, without changing the dataset.

**The human decides** whether to change the dataset, because its committed log likelihoods, witnesses and parity values all change with it. If yes: change `noise_sigma` in `simulators/interferometer.py`, regenerate what depends on it, and say in the notes which older results used the noisy version.

Source: cloud Adaptation shift, 2026-12-28 (PyAutoLabs/autolens_profiling#602). Note: `wiki/research/adaptation_interferometer_properties.md`.
