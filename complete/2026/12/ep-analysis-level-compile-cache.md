- completed: 2026-12-28
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1904
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/671
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1904

Cloud Growth shift on EP of 2026-12-28. Merged on the human's command in chat ("Yes prm and wrap this all up"), as 36a850779.

- **What changed:** the JAX likelihood of an EP factor is compiled once for searches that sample the likelihood (nested samplers), not once per sweep. A Nautilus run with three factors that are slow to compile took 81 s instead of 169 s. `PYAUTO_JAX_EP_COMPILE_CACHE=0` turns it off.
- **Left:** MCMC searches and minimizers, in `draft/feature/autofit/reuse_the_compiled_likelihood_for_every_kind.md`.
- **Limit:** a compiled likelihood is not renewed if a module global or class attribute that it reads changes.

## Original prompt

# EP: cache the compiled JAX likelihood on the Analysis across factor steps

Type: refactor
Target: PyAutoFit
Repos:
- PyAutoFit
Themes:
- graphical-ep
- jax
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: glance
Witness: an EP run over N AnalysisFactors with a JAX likelihood logs "JAX jit compiling vectorized (vmap) likelihood function" N times in total across M factor steps (once per analysis), not N*M times; the per-factor compile is paid on step 1 only and the per-step wall-clock drops by the compile cost from step 2 on.
Review-minutes: 3
Unattended: ready
Lane: any
Blocked-by: PyAutoFit#1904
Filed: 2026-09-17

**Cloud Growth shift on EP, 2026-12-28 (PyAutoMind#671):** done in PyAutoFit#1904 (open) for the searches that sample the likelihood (nested samplers). MCMC searches and minimizers are left, in `draft/feature/autofit/reuse_the_compiled_likelihood_for_every_kind.md`. Close this when #1904 is merged.

Follow-up split out of PyAutoFit#1631 (release each EP factor search's internals
so JAX executables are collectable). That fix bounds memory to one factor
search's executables; it does not stop the recompile.

Every EP factor step builds a fresh `Fitness` for the same `Analysis`
(`autofit/non_linear/search/nest/nautilus/search.py`, the `Fitness(...)` in
the `force_x1_cpu or analysis._use_jax` branch), and `Fitness._vmap` /
`_jit` / `_grad` are per-instance `cached_property` compile caches
(`autofit/non_linear/fitness.py`). So slope_hierarchy_scale job 342410 logged
76 compiles for 25 analyses over ~3 steps: one compile per factor search, each
about 2-3 s of an ~8 min search.

Proposal: cache the compiled callables on the `Analysis` (or a small
per-analysis registry the `Fitness` consults) keyed by the compile-affecting
statics: `use_jax_vmap`, `fom_is_log_likelihood`, `convert_to_chi_squared`,
`resample_figure_of_merit`, `log_likelihood_ceiling`, the traced assertions
and the ordered prior-id tuple of the model. Invalidate for analyses that read
the EP cavity (an `EPAnalysisFactor`-style analysis whose likelihood closes
over per-step state). Prove it with a test that counts compiles over two
`optimise` calls on one `AnalysisFactor` (mock the compile path, assert one
compile) and with the same 5-factor JAX witness script used on #1631.

Keep the #1631 release in place: the cache must hold the compiled callable,
never the `Fitness` or the sampler, or the retention chain returns.
