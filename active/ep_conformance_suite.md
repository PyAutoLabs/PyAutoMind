# EP conformance suite over every prior family and every factor search

Type: feature
Target: PyAutoFit
Repos:
- PyAutoFit
- autofit_workspace_test
Themes:
- graphical-ep
- samplers
Difficulty: large
Autonomy: supervised
Priority: high
Status: active
Consequence: judge
Witness: `test_autofit/graphical/functionality/test_ep_conformance.py` covers every registered search and every prior class, fails if one has no entry, and fails on the PyAutoFit commit before #1862 (`0bb8ebc4f`); the pass / fail / unsupported table is on the issue and each failing cause is filed as its own bug prompt.
Review-minutes: 25
Unattended: never
Lane: any
Epic: graphical-ep
Filed: 2026-12-17
Issued: 2026-12-17

## Original request

Plan, then (after the human approves) build a conformance suite for PyAutoFit's expectation propagation (EP) over every supported prior family and every search that can drive an EP factor.

Background: on 2026-12-17 two EP bugs were fixed and merged (PyAutoFit#1862, #1863): Nautilus ignored the cavity on Uniform/LogUniform priors, and EP lost transformed priors after one sweep. They had gone unnoticed since August 2025 because existing EP tests used Gaussian priors with Dynesty; the first flat-prior science run exposed them. A third bug, the EP log evidence, was fixed in #1865. The human asked whether all priors and samplers are heading towards working robustly; this suite is what would show it.

Scope:
- Priors: Uniform, LogUniform, Gaussian, TruncatedGaussian, LogGaussian.
- Searches: every registered search (nested, MCMC, gradient), plus the Laplace optimiser in both projection modes. Both NumPy and JAX likelihoods where supported.
- Problem: a small shared-parameter fit with an answer known by quadrature (two and three factors, one wider than the cavity), as in `test_autofit/graphical/functionality/test_ep_uniform_priors.py`.
- Check per cell: shared mean and width against the exact answer; unshared parameters keep their priors over several sweeps; the search samples the cavity, not the original prior; evidence correct where the search gives one. A combination that cannot work must raise a clear error, never return a wrong answer silently.

A fast deterministic tier goes in the unit tests and a slower real-search tier in `autofit_workspace_test`. It starts with a one-off run that produces a pass / fail / unsupported table. Each failing cell is filed as its own bug; none is fixed in the same PR.

## Rulings (human, plan approval 2026-12-17)

1. Maximum-likelihood searches (Drawer, BFGS, LBFGS, MultiStart*) are unsupported in EP and must raise.
2. If any factor search gives no evidence, EP must not report a total as if it were an evidence.
