# EP accepts maximum-likelihood searches and returns wrong posteriors

Type: bug
Target: PyAutoFit
Repos:
- PyAutoFit
- autofit_workspace_test
Themes:
- graphical-ep
Difficulty: small
Autonomy: supervised
Priority: high
Status: active
Consequence: judge
Witness: the seven `test_maximum_likelihood_search_is_refused` cases in `test_ep_conformance.py` pass with their xfail markers removed, and `scripts/graphical/ep_conformance/ep_maximum_likelihood.py` in autofit_workspace_test passes with its known failures removed.
Review-minutes: 10
Unattended: needs-slicing
Lane: any
Epic: graphical-ep
Filed: 2026-12-17
Issued: 2026-12-17
Parent: PyAutoFit#1868 (EP conformance suite)

## What happens

Drawer, BFGS, LBFGS and the four MultiStart searches return a single point. EP projects it as if it were a posterior, so it gets a width of about zero, or a factor whose update then fails and keeps its prior. All seven searches are wrong for all five prior families, and none raises; some runs log a collapse or stale-factor warning.

Two factors sharing a Uniform prior, exact answer 1.520 +/- 0.179, unshared parameters 5 +/- 1:

| Search | Shared | Unshared widths |
|---|---|---|
| Drawer | 1.252 +/- 6e-10 | 0.06, 0.04 |
| LBFGS | 1.544 +/- 0.277 | 0.03, 0.01 |
| MultiStartAdam | 1.600 +/- 5e-9 | 0.00, 2.82 |
| MultiStartLion | 1.250 +/- 0.581 (its starting message) | 0.00, 2.82 |

## Decision (human, 2026-12-17)

These searches are unsupported in EP and must raise. `LaplaceOptimiser` already covers the case of a peak with a width.

## Watch out for

- `factor_step` catches `ValueError`, `RuntimeError`, `InitializerException` and `ProjectionException` as one failed update and carries on. Raise `af.exc.SearchException`, or refuse when `EPOptimiser` is built.
- The searches declare `posterior_kind = "point"`, so the refusal can read the declaration and need not list names.
- A search set on one factor (`AnalysisFactor(optimiser=...)`) must be refused too.
