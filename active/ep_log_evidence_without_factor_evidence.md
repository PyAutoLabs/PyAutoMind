# EP reports a log evidence when its searches estimate none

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
Status: draft
Consequence: judge
Witness: `test_no_total_evidence_from_mcmc` in `test_ep_conformance.py` passes with its xfail marker removed, and the Emcee, Zeus and BlackJAXNUTS scripts in `scripts/graphical/ep_conformance` pass with their known failures removed.
Review-minutes: 10
Unattended: ready
Issued: 2026-12-17
Verified: 2026-12-17 b329f639 (PyAutoFit), d4d7da29 (autofit_workspace_test)
Lane: any
Epic: graphical-ep
Filed: 2026-12-17
Parent: PyAutoFit#1868 (EP conformance suite)

## What happens

`SearchFactorOptimiser.optimise` records a log evidence of 0.0 for a search that estimates none (Emcee, Zeus, BlackJAXNUTS). `EPMeanField.log_evidence` adds those zeros to the terms it does have and returns a finite number, with no warning.

Two factors sharing a Uniform prior: Emcee gives -0.23, Zeus -0.56 and NUTS -0.66. The exact value is -4.89. A user comparing models would not know the numbers mean nothing. The posteriors are right.

PyAutoFit#1865 listed this as not fixed.

## Decision (human, 2026-12-17)

If any factor search gives no evidence, EP must not report a total as if it were one.

## To decide in the plan

Return `None`, return `nan`, or raise. Check what reads `log_evidence`: `EPHistory(evidence_tol=...)`, `ep_history.csv` and the results text.

## Answers from the human
- 2026-12-17, at the launch of shift 2026-12-17-pm: return NaN when any factor search gives no evidence (not `None`, not an exception). It is the convention the EP code and `ep_history.csv` already use.
