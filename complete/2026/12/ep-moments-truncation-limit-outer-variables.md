- completed: 2026-12-24
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1891 (merged 9fc8fd8e1f)
- workspace-pr: https://github.com/PyAutoLabs/autofit_workspace_test/pull/135 — **still open on 2026-12-24**. It sets `SCATTER_CHECK_GATES = True`; until it merges, the witness script on main reports the scatter check but does not gate on it. #1891 had to merge first, and has.
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1891
- approved: merged on the human's message "merge PyAutoFit#1896 with PyAutoNerves#230, then #1891"; closed here on the human's word, with #135 open
- review: by the orchestrating session of the 2026-12-22 cloud Growth run (PyAutoMind#654), not a separate review agent; CI green. Before merging, the graphical, aggregator, database and message tests passed on #1891 combined with that day's main; the merged tree is the tested one, and its CI on main is green.
- summary: EP's moments projection keeps a bounded variable inner when at most 1e-6 of its cavity lies beyond the limit (about 4.75 std), so hierarchical factors with truncated priors no longer fall back to the mode path. If the integrated density reaches a limit after all, that variable goes back to full quadrature. EP results change for hierarchical models with truncated priors. Witness on the PR branches: 5/5 seeds within 0.5 std_ref (4/5 on main before). `analytic_gaussian_collapse.py` goes from 13 s to 82 s.
- known limits: some hierarchical updates still end `BAD_PROJECTION` in seeds 1-4, cause not traced.

## Original prompt

# EP moments projection: a distant truncation limit makes a variable an outer one, so the factor falls back to mode

Type: bug
Target: PyAutoFit
Repos:
- PyAutoFit
- autofit_workspace_test
Themes:
- graphical-ep
Difficulty: small
Autonomy: supervised
Priority: normal
Status: draft
Consequence: judge
Witness: `autofit_workspace_test/scripts/graphical/analytic_gaussian_collapse.py` passes 5/5 seeds with `SCATTER_CHECK_GATES = True` (scatter within 0.5 std_ref of the closed form).
Review-minutes: 10
Unattended: ready
Lane: any
Epic: graphical-ep
Filed: 2026-12-17
Parent: PyAutoFit#1876

## What happens

This was the "second item" of `ep_moments_loggaussian_transformed_scatter.md`. PyAutoFit#1876 fixed the two Jacobian bugs and left this one out, because it changes which variables are integrated and has its own witness.

In `analytic_gaussian_collapse.py` the drawn x_i, the parent mean and the parent scatter all carry `TruncatedGaussianPrior(..., 0, 100)`. `moments.split_variables` makes every variable with a finite limit an outer variable (`_has_bounded_support`). Each hierarchical factor then has 3 outer variables, above `moment_max_outer=2`, so every update falls back to the mode path (62 of 62 calls on 2026-09-30).

Seed 0 therefore gives a scatter of 9.29 +/- 3.53 where the closed form is 6.57 +/- 2.88, 0.945 std_ref away.

## What was tried

`moment_max_outer=3` is not the answer. At `n_quadrature=16` five seeds took 25-40 s each instead of 4-5 s, and four ended STALE. At 32, two seeds did not finish in 10 minutes.

## Proposed change

The limits on mu and x_i are about 50 std from their posteriors. Only a scale, or a variable whose cavity window (mean ± `quadrature_half_width` · std) reaches a limit, needs quadrature. Keep the others inner, with the limit enforced by the conditional Laplace approximation.

Since PyAutoFit#1876 the inner approximation is made in the message's base coordinate, and its Newton polish does not apply limits. Check what a polish step does when it crosses one.
