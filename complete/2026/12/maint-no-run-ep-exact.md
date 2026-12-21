## maint-no-run-ep-exact
- issue: https://github.com/PyAutoLabs/autofit_workspace_test/issues/133
- completed: 2026-12-21
- workspace-pr: https://github.com/PyAutoLabs/autofit_workspace_test/pull/134 (merged 262dbdff67)
- approved: shift brief 2026-12-21-pm (tier judge); merged by human /prm ("Merge all green") 2026-12-21
- summary: graphical/ep_exact.py passes and comes off the no_run list. CI GREEN.

## Original prompt

# Maintenance: NEEDS_FIX since 2026-08-03: EP parked as not release-ready alongside graphical/ep.py. Pass

Type: maintenance
Target: autofit_workspace_test
Repos:
- autofit_workspace_test
Difficulty: small
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-12-21
Consequence: judge
Witness: the entry is gone from the repo's no_run.yaml and the script passes under the smoke cap
Review-minutes: 9
Lane: local-dev
Unattended: ready
Verified: 2026-12-21 5bba1df9 (autofit_workspace_test)
Source-key: no_run:autofit_workspace_test/graphical/ep_exact.py

**Re-check first.** Filed from the `census` source (board census rows, 3.0 h old). Before any work, re-read the no-run census (`batch maintain --dry-run --sources census`) and the repo's `no_run.yaml`: if the entry is gone, close this draft as already fixed and stop.

Finding (`census`, key `no_run:autofit_workspace_test/graphical/ep_exact.py`):
> NEEDS_FIX since 2026-08-03: EP parked as not release-ready alongside graphical/ep.py. Passes today, but shares the EP machinery whose message projection is unstable. See PyAutoFit #1332 F10.

Evidence:
```json
{
 "date": "2026-08-03",
 "entry": "graphical/ep_exact.py",
 "marker": "NEEDS_FIX",
 "measured": false,
 "prompt": "Use the bug skill. no_run: autofit_workspace_test graphical/ep_exact.py NEEDS_FIX since 2026-08-03 \u2014 EP parked as not release-ready alongside graphical/ep.py. Passes today, but shares the EP machinery whose message projec. Reproduce before fixing: stale markers have evaporated before",
 "reason": "EP parked as not release-ready alongside graphical/ep.py. Passes today, but shares the EP machinery whose message projection is unstable. See PyAutoFit #1332 F10.",
 "repo": "autofit_workspace_test"
}
```

Paths: `graphical/ep_exact.py`, `no_run.yaml`

**Tier.** `Consequence: judge` is this finding's floor; never lower it.

Never: release, rehearse, dispatch a release or build workflow, force, or add a quarantine entry. A fix in a repo whose `main` CI is red needs the human's corrective exception to ship (AUTONOMY.md).

<!-- maint-key: no_run:autofit_workspace_test/graphical/ep_exact.py -->
<!-- filed 2026-12-21 by the maintenance writer (PyAutoBrain#733) -->
