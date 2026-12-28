# Reuse the compiled likelihood for every kind of EP factor fit

Type: feature
Target: PyAutoFit
Repos:
- PyAutoFit
Themes:
- graphical-ep
- jax
Difficulty: medium
Autonomy: supervised
Priority: low
Status: formalised
Consequence: judge
Witness: an EP run with an MCMC search and a JAX likelihood compiles once per factor, with samples identical to those of a run without the cache.
Review-minutes: 8
Unattended: ready
Lane: any
Blocked-by: PyAutoFit#1904
Filed: 2026-12-28

EP now compiles the JAX likelihood of a factor once, but only for searches that sample the likelihood (nested samplers). MCMC searches and minimizers compile a log posterior with the cavity built in, so they still compile in every step. Passing the parameters of the priors as arguments would let them share one compilation. Latent-variable functions also compile in every step.

Check at the size of PyAutoFit#1631 (25 factors) that memory stays bounded: the compiled code of every factor now lives as long as the factor.

Source: cloud Growth shift on EP of 2026-12-28 (PyAutoMind#671, PyAutoFit#1904).

<!-- formalised by the Intake (Conception) Agent on 2026-12-28 from file:/tmp/claude-0/s/199702507893/scratchpad/fu/e.md -->
