Retired as covered at the /prm close-out of `ep-conformance-stale-known-failure`, 2026-12-19.

The Heart reason this draft was filed from — `autofit_test scripts/graphical/ep_laplace.py` failing in
cloud#50308230156 — was the EP conformance suite reporting `FAIL (18/20)` because its stale
`("Laplace moments", "TruncatedGaussian")` known failure had started to pass after PyAutoFit#1877. The
draft deferred to that task. autofit_workspace_test#131 removed the entry (witness: `ep_laplace.py`
`PASS (20/20)`, exit 0) and merged on 2026-12-19, so this draft's work is inside
`complete/2026/12/ep-conformance-stale-known-failure.md`. Its Witness (a fresh Heart verdict without the
reason) is met at the next workspace validation run.

- covered-by: complete/2026/12/ep-conformance-stale-known-failure.md
- workspace-pr: https://github.com/PyAutoLabs/autofit_workspace_test/pull/131

## Original prompt

# Heart green: workspace validation not passing (1 failed, cloud#50308230156: autofit_test scripts/graphi

Type: maintenance
Target: workspaces
Difficulty: small
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-12-18
Consequence: judge
Witness: a fresh Heart verdict (under 6 h old) no longer lists the reason
Review-minutes: 9
Lane: local-dev
Unattended: ready
Source-key: script:autofit_test/scripts/graphical/ep_laplace.py

**Re-check first.** Filed from the `release` source (local readiness, 0.0 h old). Before any work, re-read Heart (`bin/heart_feed.py`, or `pyauto-heart readiness --json`): if the reason below is gone, close this draft as already green and stop.

Finding (`release`, key `script:autofit_test/scripts/graphical/ep_laplace.py`):
> [yellow] workspace validation not passing (1 failed, cloud#50308230156: autofit_test scripts/graphical/ep_laplace.py)

Heart reason (yellow, verbatim):
> workspace validation not passing (1 failed, cloud#50308230156: autofit_test scripts/graphical/ep_laplace.py)

Rule `workspace-script` → fixable-dev: reproduce and fix the failing workspace script.

Evidence:
```json
{
 "action": "reproduce and fix the failing workspace script",
 "rule": "workspace-script",
 "severity": "yellow",
 "text": "workspace validation not passing (1 failed, cloud#50308230156: autofit_test scripts/graphical/ep_laplace.py)"
}
```

Paths: `autofit_test scripts/graphical/ep_laplace.py`

**Tier.** `Consequence: judge` is this finding's floor; never lower it.

Never: release, rehearse, dispatch a release or build workflow, force, or add a quarantine entry. A fix in a repo whose `main` CI is red needs the human's corrective exception to ship (AUTONOMY.md).

<!-- maint-key: script:autofit_test/scripts/graphical/ep_laplace.py -->
<!-- filed 2026-12-18 by the maintenance writer (PyAutoBrain#733) -->
