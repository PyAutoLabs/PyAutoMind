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
