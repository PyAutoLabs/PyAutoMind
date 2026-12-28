- completed: 2026-12-28
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1913
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/671 (follow-up)
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1913

Merged on the human's `/prm`.

- **What changed:** the JAX likelihood of an EP factor is compiled once for Emcee and Zeus too, and the function of its latent variables once unless its trace changes. With 25 factors and 6 sweeps: 25 compilations, not 150, for about 21 MB of memory.
- **Existing fits:** the last digit of some log posteriors can differ in Emcee and Zeus fits of EP factors with a JAX likelihood, which can change their samples. The human accepted this as the default on 2026-12-28. The samples were identical in every EP run compared, one of them with PyAutoGalaxy. `PYAUTO_JAX_EP_REUSE_LOG_POSTERIOR=0` turns it off.
- **Not covered:** NUTS, SMC and NSS compile their own loop at every step. EP takes no minimizers, so nothing is reused for them.
- **Not tested:** PyAutoLens likelihoods and GPU.

## Original prompt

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
Issued: 2026-12-28
Filed: 2026-12-28

EP now compiles the JAX likelihood of a factor once, but only for searches that sample the likelihood (nested samplers). MCMC searches and minimizers compile a log posterior with the cavity built in, so they still compile in every step. Passing the parameters of the priors as arguments would let them share one compilation. Latent-variable functions also compile in every step.

Check at the size of PyAutoFit#1631 (25 factors) that memory stays bounded: the compiled code of every factor now lives as long as the factor.

Source: cloud Growth shift on EP of 2026-12-28 (PyAutoMind#671, PyAutoFit#1904).

<!-- formalised by the Intake (Conception) Agent on 2026-12-28 from file:/tmp/claude-0/s/199702507893/scratchpad/fu/e.md -->
