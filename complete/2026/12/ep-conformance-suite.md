## ep-conformance-suite

- issue: https://github.com/PyAutoLabs/PyAutoFit/issues/1868 (closed)
- completed: 2026-12-17
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1869 — MERGED 72f26789cf via human /prm
- workspace-pr: https://github.com/PyAutoLabs/autofit_workspace_test/pull/121 — MERGED 0a7d6e9299 via human /prm
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1869

### What shipped

- `test_autofit/graphical/functionality/test_ep_conformance.py`: every registered search is shown to sample the cavity for all five prior families, and EP is checked against a posterior and evidence known by quadrature. A search or prior class with no entry fails a test.
- `scripts/graphical/ep_conformance/` in autofit_workspace_test: the same problem with real searches, run nightly (12 minutes in total, slowest script 112 s on a quiet laptop). `--full` runs the whole matrix.
- The pass / evidence / unsupported table is on the issue.

### Result

- Posterior right for all eight sampling searches and Laplace, in every family run.
- Failing causes, filed and not fixed: `ep_accepts_maximum_likelihood_searches`, `ep_log_evidence_without_factor_evidence`, `ep_moments_inner_transform_jacobian`. Each has a strict xfail or a `KNOWN_FAILURES` entry that the fix must remove.
- Found on the way: `ep_restores_another_models_results`.

### Human rulings (2026-12-17)

- Maximum-likelihood searches are unsupported in EP and must raise.
- If any factor search gives no evidence, EP must not report a total as if it were one.

### Traps

- EP runs that share an output folder return each other's results. The scripts give every cell its own temporary folder.
- SMC's default 256 particles are too few for the tolerances: the mean of three factors scatters by a quarter of a width. The suite uses 2000. Raise a search's budget; do not loosen a tolerance.
- `factor_step` catches `ValueError` and `RuntimeError`, so a refusal must be `af.exc.SearchException` or be raised when the optimiser is built.

### Seen, not filed

- Laplace `mode` with a truncated shared prior and a U(0, 20) unshared prior never updates one factor; EP warns and returns the result.
- `nautilus_refuses_one_parameter_prior_factors_in_ep` looks fixed by PyAutoFit#1862: with Nautilus as the default search, all three prior factors update. Left open for the human.

## Original prompt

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
