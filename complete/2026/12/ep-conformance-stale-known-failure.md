The EP conformance suite's stale `("Laplace moments", "TruncatedGaussian")` known failure is removed;
`KNOWN_FAILURES = {}`.

PyAutoFit#1877 fixed `ep_moments_inner_transform_jacobian`, so the two cells now pass the evidence
check, and `ep_laplace.py` treats a known failure that passes as a failure: it had reported
`EP CONFORMANCE: FAIL (18/20)` since the 2026-12-18 nightly (cloud#50264623743, re-run
cloud#50308230156), the organism's YELLOW reason that day.

Verification: reproduced on main 5eb5e23 (18/20, exit 1); witness on the branch
`EP CONFORMANCE: PASS (20/20)`, exit 0; targeted smoke selected nothing; Heart dev-ship scoped to
autofit_workspace_test GREEN; independent review CLEAN. CI green. Merged unchanged by the human's /prm,
2026-12-19. The `autofit_test graphical` cloud smoke leg confirms it on the next run.

Retired as covered at close-out: the maintenance drafts
`maint_script_autofit_test_scripts_graphical_ep_laplace_py` (it had deferred to this task) and
`maint_ci_pyautoheart_workspace_smoke` (its verdict: downstream red, fixed by this task), and the
red-sweep bugs `workspace_sweep_red_50264623743` and `workspace_sweep_red_50308230156` (their only failing
script was `ep_laplace.py`).

- issue: https://github.com/PyAutoLabs/autofit_workspace_test/issues/129
- workspace-pr: https://github.com/PyAutoLabs/autofit_workspace_test/pull/131

## Original prompt

# EP conformance: remove the stale `Laplace moments` / `TruncatedGaussian` known failure

Type: bug
Target: autofit_workspace_test
Repos:
- autofit_workspace_test
Themes:
- expectation-propagation
- smoke
Difficulty: small
Autonomy: supervised
Priority: high
Status: formalised
Consequence: glance
Review-minutes: 2
Unattended: ready
Verified: 2026-12-18 5eb5e237 (autofit_workspace_test)
Lane: any
Witness: `python scripts/graphical/ep_conformance/ep_laplace.py` exits 0 with all 20 cells passing, and the Heart workspace smoke leg `autofit_test graphical` is green
Filed: 2026-12-18

## Symptom

The Heart workspace smoke has failed since the 2026-12-18 09:16Z nightly (cloud#50264623743,
re-run cloud#50308230156) on `autofit_test scripts/graphical/ep_conformance/ep_laplace.py`:

```
Laplace moments      TruncatedGaussian  2 factors NumPy  FAIL [], expected ['evidence']
Laplace moments      TruncatedGaussian  3 factors NumPy  FAIL [], expected ['evidence']
EP CONFORMANCE: FAIL (18/20)
```

Reproduced locally on main (2026-12-18). These are unexpected passes, not regressions.
PyAutoFit#1877 (`ep-moments-transform-jacobian`, merged 2026-12-18 08:50Z) fixed the bug that
`KNOWN_FAILURES` in `scripts/graphical/ep_conformance/conformance.py` records as
`("Laplace moments", "TruncatedGaussian"): ("evidence", "ep_moments_inner_transform_jacobian")`.
The module docstring says a known failure that starts to pass fails the script, so the fix has to
remove the entry. #1877 did not.

## Fix

Delete that one `KNOWN_FAILURES` entry (leave the dict, empty, with its docstring rule intact).
Check no other `ep_conformance/*.py` script still expects it. No library change.

## Done when

The Witness holds; Heart's workspace-validation reason clears on the next smoke.
