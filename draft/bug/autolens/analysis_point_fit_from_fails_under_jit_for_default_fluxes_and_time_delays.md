# jax.jit(AnalysisPoint.fit_from) fails with the default flux and time-delay fits

Type: bug
Target: PyAutoLens
Repos:
- PyAutoLens
Themes:
- point-source
- jax
Difficulty: small
Autonomy: supervised
Priority: low
Status: formalised
Consequence: judge
Witness: `jax.jit(analysis.fit_from)` returns a fit for the default and the solved flux and time-delay classes, with the same log likelihood as the unjitted call.
Review-minutes: 5
Unattended: ready
Lane: any
Filed: 2026-12-26

`autolens/point/model/analysis.py:542` registers only the `Solved` flux and time-delay fit classes with JAX. With the defaults, `jax.jit(analysis.fit_from)` raises `TypeError`, because it returns a `FitFluxes` or `FitTimeDelays` that JAX does not know.

Reproduced on `main` (0309492035d2). Positions-only fits and the `Solved` classes work. The log likelihood function is not affected, so model fits run.

Source: cloud Remodelling shift, 2026-12-26; filed at the human's request.
