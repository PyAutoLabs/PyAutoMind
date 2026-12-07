## factor-graph-fallback
- issue: https://github.com/PyAutoLabs/PyAutoFit/issues/1826
- completed: 2026-12-07
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1827
- workspace-pr: https://github.com/PyAutoLabs/autolens_workspace/pull/736
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1827

- `FactorGraphModel.fallback_analysis()` returns a copy of the graph whose factors wrap each factor analysis's fallback, or `None` when no factor has one; the original graph is untouched. JAX factor-graph fits (every cluster script) now reach the CertifiedPointSolver rescue hook from PyAutoFit#1825 / PyAutoLens#913.
- Pilot, cluster/simple image-plane, 3,000 likelihood calls: 193 of 266 flagged rows rescued, 73 resampled; peak RSS 2.03 -> 3.11 GB (about 1.5x).
- Expectation-propagation fits already reached the hook (per-factor `search.fit`), so no follow-up was filed.
- autolens_workspace#736 updates the prose in four cluster scripts: graph fits rescue flagged rows, with a memory note.
- Trap found and fixed in #1827: the PyAutoFit unit suite forked worker pools after JAX had started (searches on `number_of_cores="auto"` resolve to the runner's cores), about 900 forks per run, and one 3.12 leg deadlocked for 45+ minutes. The autouse fixture `one_detected_core` in `test_autofit/conftest.py` patches `autonerves.environment.detect_cores` to 1. Fork warnings fell from 1,896 to 120 (all deliberate multi-core tests), and suite time fell from 11m43s to 9m37s.
- Gates: tests (autofit 4440, autogalaxy 2815, autolens 1332), independent Opus review CLEAN, Heart GREEN, CI GREEN on 75417d74 and 7935db15. Merged by human /prm on 2026-12-07.

## Original prompt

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
