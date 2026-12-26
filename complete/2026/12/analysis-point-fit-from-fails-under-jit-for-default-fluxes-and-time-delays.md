- completed: 2026-12-26
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/989
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/667

One of seven fixes in PyAutoLens#989, merged on 2026-12-26 on the human's word in chat. Its pending release is tracked in `galaxy-model-visibilities-drop-ordinary-light.md`.

- **Witness met:** `jax.jit(analysis.fit_from)` returns a fit for the default and the solved flux and time-delay classes, and its likelihood agrees with the unjitted call to 1e-8.
- **Left, not filed:** it still fails when a point profile is a fixed instance, not a model.

## Original prompt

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
