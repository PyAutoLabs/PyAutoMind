# Use the exact EP factors in a FactorGraphModel, with an IC50 example

Type: feature
Target: PyAutoFit
Repos:
- PyAutoFit
- autofit_workspace_test
Themes:
- graphical-ep
Difficulty: medium
Autonomy: supervised
Priority: normal
Memory: wiki/methods/concepts/expectation-propagation.md
Status: formalised
Consequence: judge
Witness: a `FactorGraphModel` with a `LinearGaussianFactor` between its priors is fitted by `optimise` with the closed form update of that factor, and an IC50-shaped script in `autofit_workspace_test` compares the time per update and the posterior with those of a sampler.
Review-minutes: 10
Unattended: needs-slicing
Lane: any

`LinearGaussianFactor`, `TruncatedNormalFactor`, `PoissonCountFactor` and `BinomialFactor` exist in `autofit.graphical` with exact updates. What is left of the plan in PyAutoFit#1338:

1. The declarative interface was not made for them: `FactorGraphModel` expects factors with a `prior_model`, and they need `EPOptimiser.from_meanfield` or an explicit `ExactFactorFit()`.
2. The IC50-shaped script of work package 2, with timings from `ep_history.csv`. One `LinearGaussianFactor` per dataset gives widths of the shared weights about 9% too small, because EP's messages are diagonal. One factor over all datasets is exact. The script should show both.
3. `LinearGaussianFactor` has no plates, so a `StochasticEPOptimiser` cannot split it.

Related: `draft/feature/autofit/ep_lbfgs_jax.md` asks for faster IC50 fits but states no target.

## Slices

1. `FactorGraphModel` accepts exact factors between its priors, and `optimise` uses their closed form update. *Witness:* the posterior agrees with `EPOptimiser.from_meanfield` on the same graph to 1e-10.
2. The IC50-shaped script in `autofit_workspace_test`. *Witness:* it prints the time per update and compares the posterior with that of a sampler.

Source: cloud Growth shift on EP of 2026-12-28 (PyAutoMind#671, PyAutoFit#1904).

<!-- formalised by the Intake (Conception) Agent on 2026-12-28 from file:/tmp/claude-0/s/199702507893/scratchpad/fu/d.md -->
