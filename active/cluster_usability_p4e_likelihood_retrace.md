---
type: feature
target: autofit
epic: cluster-usability
phase: 4e
issue: https://github.com/PyAutoLabs/PyAutoFit/issues/1852
---

# Cluster usability 4e: stop PyAutoFit tracing the likelihood twice for nothing

## Why (evidence: `p4e/eager_hessian_sites.md`)

After 4d, the cold laptop Pandora run still makes 21 Hessian calls of about 10 s each. They are not stray eager calls. Each group of 7 is one full JAX trace of the 7-source likelihood, tracing `jacobian_from` once per source. There are three traces:

| Site | What it is | Laptop cold | Needed? |
|---|---|---|---|
| A | `preflight.trace_preflight`: `jax.eval_shape` of the vmapped fitness on a throwaway `Fitness`, a fail-fast check | about 80 s | the check yes, the separate trace no |
| B | the search's first jitted batch, i.e. the likelihood compile | about 290 s | yes |
| C | `SearchUpdater._profile_and_summarize`: calls the fitness once at a new (1, n) shape only to time it, so JAX retraces and recompiles | about 275 s | no |

**Side bug at site C:** the timing it reports includes the compile. The cold run's `search.summary` gives a likelihood evaluation time of 86.4 s and an expected time of 4:47:59. A real batch of 50 takes 0.01 to 0.05 s.

## Fix (PyAutoFit only)

**F1, site C.** Time the likelihood with the objective the search already compiled:
- tile the max-likelihood vector to the batch width the search used;
- call the compiled batched function and block until it's done;
- divide by the width.

If the batch width isn't known, fall back to the sampler's own timing; never trigger a new compile.

- Saves about 275 s per cold run, and about 95 s with a warm compile cache.
- Samples and results stay bit-identical. Only the summary's timing lines change, and they become correct.

**F2, site A.** Two options:
- **(a)** Run the preflight check on the real `Fitness` the search then uses, at the search's batch width, so JAX reuses the trace. Bit-identical. This is the larger change, and trace reuse has so far only been confirmed on a toy example.
- **(b)** Skip the preflight for searches that compile the batch straight away anyway, like Nautilus. Bit-identical, but the early error message is lost.

My recommendation: F1, plus F2(a) only if the worker shows the trace really is reused on Pandora; otherwise ship F1 alone.

**Not in scope:** site B, the real compile. Cutting it needs a cheaper trace, for example jitting the per-plane deflections, which is not bit-identical and needs its own study.

## Checks
- **Identity:** samples, result files and the max-likelihood instance are bit-identical before and after on a short fixed-seed Pandora run, and on a toy model with Nautilus, Dynesty and an MLE search.
- **Trace count:** jax.monitoring compile and trace events counted before and after, expecting 3 traces to drop to 1 (or 2 with F1 alone).
- **Tests:** a new PyAutoFit test checks that the summary timing doesn't recompile. PyAutoFit's Tests are already red on main, so the existing failures are recorded first and must stay the same set.
- **Smoke tests** for the affected workspaces.
- **Timing:** one cold laptop tutorial run with the 4c harness.

Merge mode is your `/prm`.

Decision (human, 2026-12-11): approved; F1, plus F2(a) if trace reuse is confirmed on Pandora. Heart RED development override invoked.
