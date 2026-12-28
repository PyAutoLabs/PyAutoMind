# `Adapt` can count rays smoothly, as an option

Shipped as PyAutoLabs/PyAutoArray#799 (merged 2026-12-28 on the human's explicit command), for PyAutoLabs/PyAutoArray#798. `smooth_counts=True` divides the signal of a mesh pixel by the summed interpolation weights instead of the number of rays. It is off by default.

- The known RTU jump of 2.79 in log likelihood fell to 0.0000007.
- Gradient searches on RTU, one simulated Euclid-like lens: 11 of 12 L-BFGS starts reached the best fit instead of 3 of 12, and leapfrog trajectories were accepted more often at every step size.
- Whole Nautilus fits of the same lens, two seeds each: log evidence up by about 3.3, lens parameters moved by at most 0.4 sigma.

Not in this PR: the change of the default and the Matern kernels, which are the follow-up task `smooth-ray-counts-default`. A real lens has not been tried.

- pending-release: PyAutoArray@https://github.com/PyAutoLabs/PyAutoArray/pull/799

## Original prompt

# Rectangular meshes: remove the likelihood steps caused by counting rays in `Adapt`

Type: research
Target: PyAutoArray
Repos:
- PyAutoArray
- autolens_profiling
Themes:
- pixelization
- inversion
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: with a smooth count, the RTU model pair of the note differs by less than 0.001 in log likelihood, and a results note compares the log evidence and lens parameters of at least one fit with the old and new counts.
Review-minutes: 15
Unattended: ready
Lane: any
Filed: 2026-12-27

**Decided by the human, 2026-12-27, in chat: `Adapt` should count rays in a way that changes smoothly.** How it is done, and what it does to real fits, is still to be shown to them.

RTU (`RectangularRTUAdaptImage`) is the mesh meant for gradient searches. Its gradient is right, and the repo's gradient check passes. But its likelihood still steps: by 2.8 between two models 8e-10 apart, on Euclid imaging near the truth.

The step comes from the `Adapt` regularization, not the mesh. `adaptive_pixel_signals_from` divides each mesh pixel's signal by the number of rays that touch it. That is a whole number, so it changes when one ray crosses into the next pixel. If the brightest pixel changes, every regularization weight moves, because the signals are divided by the largest. With the counts held fixed the two models differ by 1e-6; put back, the step returns.

A candidate, tried the same evening at one model: divide by the sum of the interpolation weights instead of the number of rays. The jump of 2.8 fell to 4e-7, the largest unusual change among 21 models fell from 2.7 to 0.08, and the gradient check still passes. The log likelihood rose by 30 at fixed regularization coefficients. Variant `weight_counts` of `rank_order.py`; no library code was changed.

To settle:

- It changes the regularization, so it changes the evidence. How much, on a real fit?
- A pixel that a ray first touches goes from no signal to that ray's signal. Does that step matter? None was found on the one slice tried.
- The NumPy and numba paths count the same way and must change with the JAX one.
- `Adapt` has open work: PyAutoArray#766 (failed evidences) and PyAutoArray#714 (mesh weighting). Check them first.
- Does it make a gradient search on RTU better? No search was run.
- It would also affect the other meshes that use `Adapt`. The ranked (Bilinear) mesh has other steps too, so this alone will not fix it.

Evidence and scripts: PyAutoLabs/autolens_profiling#598, `wiki/research/adaptation_gradient_rectangular.md` and `scripts/misc/gradient/rank_order.py`.

Related: `draft/research/autolens_profiling/densely_non_smooth_pixelized_likelihoods_what_gr.md`, `draft/research/autoarray/delaunaynn_likelihood_steps_from_split_areas.md`.

Source: cloud Adaptation shift, 2026-12-27.

## Decision and next test (2026-12-27, in chat)

The human: "test whether it helps gradient searches on RTU but I am happy to be working towards that becoming default for Adapt it sounds like how it should behave". So the aim is `smooth_counts=True` as the default of `Adapt`. No default has been changed yet.

**Plan, written before any of its runs.** One simulated Euclid-like lens (1528 pixels, peak S/N 32, no lens light), RTU image mesh 20x20, sub-size 2. Eight free parameters: Einstein radius, two ellipticities, two shears, and the three of `Adapt`. Each is mapped to an unbounded one, and the target is the posterior. The option off and on, everything else the same.

1. *Optimisers.* L-BFGS and Adam from the same 12 starts. A start succeeds if it ends within 1 of the best log posterior its own arm found with either optimiser. The option helps if at least 4 more of the 12 starts succeed with it. A difference of 1 to 3 is unclear.
2. *Hamiltonian trajectories.* From 32 draws of a Gaussian approximation at each arm's best model, the same momenta, 8 leapfrog steps, at step sizes 0.4, 0.2 and 0.1. The option helps if the mean acceptance is higher by at least 0.05 at any of them and the 95 % bootstrap interval of the paired difference excludes 0. Prediction: without it, the energy error stops falling as the step size falls.

One lens and one noise draw, so a result is for this case only.

## Result of the gradient search test (2026-12-28)

**It helps gradient searches on RTU, in the one case tested.** One simulated Euclid-like lens (1528 pixels, peak S/N 32, no lens light), RTU image mesh 20x20, 8 free parameters. The rules were written in PyAutoMind before the runs.

| Same starts and settings | Off (as now) | On |
|---|---:|---:|
| L-BFGS starts within 1 of the best log posterior found with the same option | 3 of 12 | 11 of 12 |
| L-BFGS runs which stopped on an error or the call limit | 10 of 12 | 0 of 12 |
| Adam (150 steps) starts within 1 of that best | 0 of 12 | 0 of 12 |
| Trajectory acceptance, step size 0.4 | 0.42 | 0.77 |
| Trajectory acceptance, step size 0.2 | 0.73 | 0.97 |
| Trajectory acceptance, step size 0.1 | 0.71 | 0.997 |
| Median energy error, step size 0.1 | 0.94 | 0.007 |

- The trajectories are 32 sets of 8 leapfrog steps, the moves which NUTS makes. Without the option the energy error stops falling as the step gets smaller, which is what jumps do.
- Each arm used the centre and scaling of its own best model. In a control added after seeing the results, off was given the centre and scaling of on: acceptance 0.23, 0.83 and 0.84, still lower at every step size.
- One start (of 12) still failed with the option on, stuck far from the lens.
- Not tested: a full NUTS run, PyAutoFit's own gradient searches (this used SciPy's L-BFGS and Optax's Adam on the PyAutoLens likelihood), real data, lens light, or other meshes.

**Whole fits: the evidence rises by about 3.3 and the lens moves by at most 0.4 sigma.** Nautilus on the same simulated lens, two seeds each. Seeds of the same option differ by about 0.2 in log evidence.

| | Off, seed 1 | Off, seed 2 | On, seed 1 | On, seed 2 |
|---|---:|---:|---:|---:|
| Log evidence | 1902.11 | 1901.89 | 1905.39 | 1905.25 |
| Best log likelihood | 1935.12 | 1935.01 | 1938.10 | 1938.05 |
| Likelihood calls | 11,150 | 11,300 | 10,550 | 10,850 |
| Einstein radius (true 1.2, error 0.0018) | 1.2008 | 1.2009 | 1.2015 | 1.2015 |
| Inner coefficient, log10 (error 0.07 off, 0.05 on) | -0.564 | -0.559 | -0.481 | -0.484 |

One lens, so neither the size nor the sign of the evidence change is general.
