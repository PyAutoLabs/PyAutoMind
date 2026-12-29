# How should gradient searches treat invalid models?

Type: research
Target: PyAutoFit
Repos:
- PyAutoFit
- PyAutoGalaxy
Themes:
- jax-gradient
Difficulty: medium
Autonomy: human-required
Priority: normal
Status: formalised
Consequence: judge
Witness: a note compares the options below on one lens model whose best fit is near an `ell_comps` magnitude of 1, for one minimizer and one HMC sampler, and the human picks one.
Review-minutes: 6
Unattended: never
Lane: any
Filed: 2026-12-29

Nested and MCMC searches without gradients now reject models which a class declares invalid (`__model_valid__`), for example elliptical components with a magnitude of 1 or more. BFGS, LBFGS, MultiStart, NUTS and SMC were left as they were, because a rejection has no gradient. They can still end at an invalid model, whose result cannot be loaded.

Options: reject as the other searches do; a smooth penalty near the limit; a parameterization which cannot leave the unit circle.

Source: cloud Growth shift of 2026-12-29.
