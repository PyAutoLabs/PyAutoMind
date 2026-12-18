## Summary
Retired as covered by `ep-moments-transform-jacobian` (PyAutoLabs/PyAutoFit#1877, PyAutoLabs/autofit_workspace_test#125). The shift worker on this task was dropped and stopped on 2026-12-17 because it overlapped that fix; the merged fix did this task's work.

## Verification
- First half of the witness held: on autofit_workspace_test main (after #125), `config/build/no_run.yaml` no longer lists `analytic_gaussian_priors`.
- Second half: the script gives `PARITY: PASS (48/48)` in about 1.5 min (independent Opus adversary review, 2026-12-18), and PR #125's smoke CI passed. Whether it stays under the nightly smoke cap is shown by the next nightly run, not checked here.
- Full record: `complete/2026/12/ep-moments-transform-jacobian.md`.

## Original prompt

# Maintenance: NEEDS_FIX since 2026-09-30: moments projection (PyAutoFit#1656) passes the gaussian and tr

Type: maintenance
Target: autofit_workspace_test
Repos:
- autofit_workspace_test
Difficulty: small
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-12-17
Consequence: judge
Witness: the entry is gone from the repo's no_run.yaml and the script passes under the smoke cap
Review-minutes: 9
Lane: local-dev
Unattended: ready
Verified: 2026-12-17 d4d7da29 (autofit_workspace_test)
Source-key: no_run:autofit_workspace_test/graphical/analytic_gaussian_priors.py

**Re-check first.** Filed from the `census` source (board census rows, 0.7 h old). Before any work, re-read the no-run census (`batch maintain --dry-run --sources census`) and the repo's `no_run.yaml`: if the entry is gone, close this draft as already fixed and stop.

Finding (`census`, key `no_run:autofit_workspace_test/graphical/analytic_gaussian_priors.py`):
> NEEDS_FIX since 2026-09-30: moments projection (PyAutoFit#1656) passes the gaussian and truncated scatter families (16/16 each) but the loggaussian family misses 11/16: log-space scatter comes back at log sigma 3.28 vs mode 1.53 / reference 1.83 - TransformedMessage moments path suspected; see PyAutoMind draft/bug/autofit/ep_moments_loggaussian_transformed_scatter.md

Evidence:
```json
{
 "date": "2026-09-30",
 "entry": "graphical/analytic_gaussian_priors.py",
 "marker": "NEEDS_FIX",
 "measured": false,
 "prompt": "Use the bug skill. no_run: autofit_workspace_test graphical/analytic_gaussian_priors.py NEEDS_FIX since 2026-09-30 \u2014 moments projection (PyAutoFit#1656) passes the gaussian and truncated scatter families (16/16 each) but the loggaussian. Reproduce before fixing: stale markers have evaporated before",
 "reason": "moments projection (PyAutoFit#1656) passes the gaussian and truncated scatter families (16/16 each) but the loggaussian family misses 11/16: log-space scatter comes back at log sigma 3.28 vs mode 1.53 / reference 1.83 - TransformedMessage moments path suspected; see PyAutoMind draft/bug/autofit/ep_moments_loggaussian_transformed_scatter.md",
 "repo": "autofit_workspace_test"
}
```

Paths: `graphical/analytic_gaussian_priors.py`, `no_run.yaml`

**Tier.** `Consequence: judge` is this finding's floor; never lower it.

Never: release, rehearse, dispatch a release or build workflow, force, or add a quarantine entry. A fix in a repo whose `main` CI is red needs the human's corrective exception to ship (AUTONOMY.md).

<!-- maint-key: no_run:autofit_workspace_test/graphical/analytic_gaussian_priors.py -->
<!-- filed 2026-12-17 by the maintenance writer (PyAutoBrain#733) -->
