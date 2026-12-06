# FactorGraphModel delegates fallback_analysis to its factors

Issue: https://github.com/PyAutoLabs/PyAutoFit/issues/1826

Consequence: judge

Found 2026-12-06 by the independent review of PyAutoLabs/PyAutoLens#909 phase 3. `af.FactorGraphModel` subclasses
`Analysis` and keeps the default `fallback_analysis() -> None`, so a JAX factor-graph fit whose factors are
`AnalysisPoint`s with the `CertifiedPointSolver` never rescues flagged rows through `Fitness.call_wrap`: they are only
resampled. Every cluster script fits through a factor graph (one `AnalysisPoint` per source), so the phase 2 rescue
(PyAutoFit#1825, PyAutoLens#913) does not reach the cluster image-plane fits it was built for.

Idea: `FactorGraphModel.fallback_analysis` returns a factor graph whose factors use each factor analysis's
`fallback_analysis()` (falling back to the original where it is None), or None when no factor has one. Check memory
(the fallback objectives are extra compiled functions) and the rescue counts in a cluster pilot. When it lands, the
autolens_workspace cluster prose ("factor-graph fits resample flagged models directly") needs updating.
