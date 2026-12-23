`graphical/ep_parity.py` runs again: its `no_run.yaml` entry is gone. Merged by [autofit_workspace_test#137](https://github.com/PyAutoLabs/autofit_workspace_test/pull/137) (issue #136), from shift 2026-12-23-am.

- The joint `DynestyStatic` fit used to stop on `maxcall=3000` before converging, so the EP comparison usually tested nothing. It now stops on `dlogz=0.5` with `seed=0, number_of_cores=1`.
- Worker's runs: joint 50.1548 +/- 0.0784 against an independent reference of 50.1478 +/- 0.0775; passes under the smoke profile (3 s) and with real searches (19 s).
- PR CI does not run this script; the mega-run and release validation do.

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
Filed: 2026-12-23
Consequence: judge
Witness: the entry is gone from the repo's no_run.yaml and the script passes under the smoke cap
Review-minutes: 9
Lane: local-dev
Unattended: ready
Verified: 2026-12-23 262dbdff (autofit_workspace_test)
Source-key: no_run:autofit_workspace_test/graphical/ep_parity.py

**Re-check first.** Filed from the `census` source (board census rows, 0.4 h old). Before any work, re-read the no-run census (`batch maintain --dry-run --sources census`) and the repo's `no_run.yaml`: if the entry is gone, close this draft as already fixed and stop.

Finding (`census`, key `no_run:autofit_workspace_test/graphical/ep_parity.py`):
> NEEDS_FIX since 2026-08-03: EP parked as not release-ready alongside graphical/ep.py. Passes today, but shares the EP machinery whose message projection is unstable. See PyAutoFit #1332 F10.

Evidence:
```json
{
 "date": "2026-08-03",
 "entry": "graphical/ep_parity.py",
 "marker": "NEEDS_FIX",
 "measured": false,
 "prompt": "Use the bug skill. no_run: autofit_workspace_test graphical/ep_parity.py NEEDS_FIX since 2026-08-03 \u2014 EP parked as not release-ready alongside graphical/ep.py. Passes today, but shares the EP machinery whose message projec. Reproduce before fixing: stale markers have evaporated before",
 "reason": "EP parked as not release-ready alongside graphical/ep.py. Passes today, but shares the EP machinery whose message projection is unstable. See PyAutoFit #1332 F10.",
 "repo": "autofit_workspace_test"
}
```

Paths: `graphical/ep_parity.py`, `no_run.yaml`

**Tier.** `Consequence: judge` is this finding's floor; never lower it.

Never: release, rehearse, dispatch a release or build workflow, force, or add a quarantine entry. A fix in a repo whose `main` CI is red needs the human's corrective exception to ship (AUTONOMY.md).

<!-- maint-key: no_run:autofit_workspace_test/graphical/ep_parity.py -->
<!-- filed 2026-12-23 by the maintenance writer (PyAutoBrain#733) -->
