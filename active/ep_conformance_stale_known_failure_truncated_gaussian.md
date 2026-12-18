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
