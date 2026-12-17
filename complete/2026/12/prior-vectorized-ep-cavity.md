- issue: https://github.com/PyAutoLabs/PyAutoFit/issues/1861
- completed: 2026-12-17
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1862, https://github.com/PyAutoLabs/PyAutoFit/pull/1863
- merged: 2026-12-17, on the human's "merge both PRs"
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1862
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1863

### What shipped
- `PriorVectorized` (Nautilus) maps a prior whose message EP replaced through that message; it used the original limits.
- `EPOptimiser` updates each `PriorFactor` exactly. The Laplace update lost Uniform priors after one sweep; the first defect hid this.
- `LogGaussianPrior` columns are filled in `PriorVectorized`. They were uninitialised in ordinary Nautilus fits too.
- JAX `value_for`, prior densities and PyTree round trips follow the replaced message.
- Two-factor toy, exact 1.520 +- 0.179: before 1.608 +- 0.206, after 1.533 +- 0.188 (NumPy) and 1.537 +- 0.180 (JAX).

### Found on the way
- EP log evidence wrong with three or more messages or damping: PyAutoFit#1864.

## Original prompt

# PriorVectorized ignores the EP cavity, so Nautilus factor searches sample the original prior

Type: bug
Target: PyAutoFit
Repos:
- PyAutoFit
Themes:
- graphical-ep
- nautilus
- priors
- jax
Difficulty: medium
Autonomy: supervised
Priority: high
Status: draft
Filed: 2026-12-13
Issued: 2026-12-17
Consequence: judge
Witness: a two-factor EP fit (an informative first factor, a broader second factor, one shared UniformPrior, Nautilus factor searches) gives the second factor's search samples drawn from the cavity, not the flat prior, and the EP mean field of the shared variable matches the analytic posterior; and `PriorVectorized(model)(unit)` equals `model.vector_from_unit_vector(unit)` for every prior family carrying a replaced (cavity) message. Both fail on 618619f30.
Review-minutes: 20
Unattended: no
Lane: any

## Request (verbatim, 2026-12-13)

"review with astra and then fix in PyAutoFit"

## What happened

Found in `Science/active/stars_dm_slope_hst` (EP pilots 421939, 421938/422310 on RAL, 2026-12-11/12):
5 lenses share one `UniformPrior(0, 2.5)` inner slope; `FactorGraphModel.optimise` with
`LaplaceOptimiser`, Nautilus factor searches (n_live 400), `use_jax=True`.

- After every successful factor step the shared variable's mean field equals that lens's stand-alone
  posterior (A_g15_r0 1.624 ± 0.210 vs stand-alone 1.621 ± 0.201; F_g15_r0 1.219 ± 0.195 vs
  1.221 ± 0.189); sweep 2 resets it to A again. EP never multiplies the lenses: its answer is the last
  successful factor.
- Lenses whose stand-alone σ exceeds the cavity σ (~0.21) give `BAD_PROJECTION` with the shared variable
  reverted (B 0.31, C 0.26, A_r1 0.28; F 0.19 passes): posterior precision minus cavity precision < 0.
- The sweep-2 search for B_g15_r0 sampled slopes 0.10–2.49 against a cavity of ~1.62 ± 0.21 (≈9σ in
  base space) and returned its stand-alone 1.247 ± 0.309.

## Cause

`SearchFactorOptimiser.optimise` (`autofit/graphical/expectation_propagation/search_factor_optimiser.py:91–96`)
attaches the cavity correctly with `prior.with_message(cavity_message)`. Nautilus
(`non_linear/search/nest/nautilus/search.py:663–668, 766–779`) maps the unit cube with
`PriorVectorized(model=model)` (`autofit/mapper/prior/vectorized.py`), which caches each prior's
original limits and applies its own Uniform / LogUniform transforms, never reading `.message`. This
happens on the NumPy and the JAX likelihood paths alike.

Runtime check (2026-12-13), cavity = a power of `UniformPrior(0, 2.5).message` (the real EP family,
a `TransformedMessage`), unit 0.16 / 0.5 / 0.84:

- `prior.value_for` (NumPy) and `model.vector_from_unit_vector`: 1.09 / 1.25 / 1.41 (the cavity)
- `PriorVectorized(model)(units)`: 0.40 / 1.25 / 2.10 (the flat prior)

## Related defects (independent Astra review, source-verified, not all runtime-checked)

The review is in the science project: `Science/active/stars_dm_slope_hst/wiki/project/2026-12-13-astra-review.md`.

1. `UniformPrior.value_for` and `LogUniformPrior.value_for` on `xp=jax.numpy` return the closed form from
   the limits and ignore the message (runtime-confirmed with a bare NormalMessage cavity:
   NumPy 1.40/1.60/1.80, JAX flat). Affects NSS, MultiStartGradient and anything mapping unit vectors on JAX.
2. `LogGaussianPrior` stores its own mean/sigma, shadowing a replaced message; `PriorVectorized` declares
   four supported classes but never enforces it and leaves LogGaussian columns uninitialised
   (`np.empty_like`, `vectorized.py:145`).
3. Uniform / LogUniform `log_prior_from_value` keep the original density on both backends (posterior-
   targeting searches, e.g. BlackJAX SMC).
4. `TransformedMessage.value_for` has no `xp` argument and its inverse transforms use NumPy/SciPy, so
   "dispatch to `self.message.value_for(unit, xp=xp)`" is not enough on JAX.

## Fix direction (to be planned and approved in start_dev)

1. `PriorVectorized`: keep the fast paths for unmodified priors bit-for-bit; for a prior whose message
   is not its default, evaluate the message's inverse CDF (preserving the transform stack); handle or
   explicitly refuse unsupported classes before allocating.
2. JAX `value_for` for Uniform / LogUniform (and LogGaussian): message-aware and traceable, e.g. for a
   transformed Uniform cavity x = L + (U − L) Φ(μ_c + σ_c Φ⁻¹(u)); unmodified priors unchanged bit-for-bit.
3. Density (`log_prior_from_value`) consistent with the message, if in scope (may be a second slice).

Tests: PriorVectorized parity with `vector_from_unit_vector` for all five families with replaced messages
(scalar and batch); default-prior JAX transform bitwise unchanged; jitted `value_for` with a real EP
cavity; a Nautilus EP test that the second factor's sampler callback sees the cavity; a two-factor EP
against the analytic posterior.

## Update 2026-12-17: a second defect, hidden by the first (both must land together)

Re-checked on `main` 0bb8ebc4f: the defect above still reproduces for Uniform and LogUniform.
Scratch monkeypatch prototypes (no source edits) on a two-factor toy: shared `UniformPrior(0, 2.5)`,
Gaussian likelihoods 1.6 ± 0.2 and 1.2 ± 0.4, two nuisance parameters per factor, Nautilus factor
searches, `LaplaceOptimiser`, `max_steps=3`, NumPy likelihood:

| Code | EP shared value | Exact |
|---|---|---|
| stock | 1.608 ± 0.206 (the first factor alone) | 1.520 ± 0.179 |
| `PriorVectorized` reads the message | factor f0 raises `ProjectionException` in sweep 2 (half its samples on a limit) | |
| that, plus an exact `PriorFactor` update | 1.523 ± 0.184 | 1.520 ± 0.179 |

**Second defect.** A `PriorFactor` is updated by a Laplace fit of the prior's *physical-space* density
times the cavity. For a Uniform prior that density is flat, and the cavity's density already carries the
transform's Jacobian, so the fitted site message has almost no precision: the prior's N(0, 1) base-space
message is lost after sweep 1. Traced: nuisance cavities go from base sigma 1 to about 1e2 in sweep 2,
which puts the samples on the prior limits. Stock Nautilus hid this because it re-applied the original
prior in every search. With the exact update the nuisance cavities stay at 1.

**Fix.** The prior is in the message family, so the update is closed form: the site message is
`prior.message`, i.e. `new_model_dist[prior] = cavity_dist[prior] * prior.message` (the `TODO: Consider
analytical solution` in `declarative/factor/prior.py`). By the same argument LogUniform is expected to be
affected and Gaussian not (no Jacobian); neither was run.

**LogGaussian outside EP.** `PriorVectorized` never fills LogGaussian columns, so an ordinary (non-EP)
Nautilus fit with a `LogGaussianPrior` gets uninitialised values. Direct call: units 0.16 / 0.5 / 0.84 came
back unchanged instead of 1.65 / 2.72 / 4.47.

## Scientific consequence

Any EP / graphical fit with Nautilus factor searches and Uniform or LogUniform shared priors has never
passed the cavity to its searches. Earlier EP results in Science projects (e.g. `ep_gnfw_slope`,
`slope_hierarchy_scale`) may need re-reading once this lands.
