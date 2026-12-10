# Maintenance: NEEDS_FIX since 2026-08-03: EP parked as not release-ready. EP message projection is unsta

Type: maintenance
Target: autofit_workspace
Repos:
- autofit_workspace
Difficulty: small
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-12-10
Consequence: judge
Witness: the entry is gone from the repo's no_run.yaml and the script passes under the smoke cap
Review-minutes: 9
Lane: local-dev
Unattended: ready
Verified: 2026-12-10 8d32a012 (autofit_workspace)
Source-key: no_run:autofit_workspace/features/expectation_propagation.py

**Re-check first.** Filed from the `census` source (board census rows, 0.6 h old). Before any work, re-read the no-run census (`batch maintain --dry-run --sources census`) and the repo's `no_run.yaml`: if the entry is gone, close this draft as already fixed and stop.

Finding (`census`, key `no_run:autofit_workspace/features/expectation_propagation.py`):
> NEEDS_FIX since 2026-08-03: EP parked as not release-ready. EP message projection is unstable: a truncated per-factor search projects an ESS=1 posterior with zero weighted variance, which EP feeds back as a delta-function prior. See PyAutoFit #1332 F10 and autofit_workspace_test graphical/ep.py.

Evidence:
```json
{
 "date": "2026-08-03",
 "entry": "features/expectation_propagation.py",
 "marker": "NEEDS_FIX",
 "measured": false,
 "prompt": "Use the bug skill. no_run: autofit_workspace features/expectation_propagation.py NEEDS_FIX since 2026-08-03 \u2014 EP parked as not release-ready. EP message projection is unstable: a truncated per-factor search projects an ESS=1 poste. Reproduce before fixing: stale markers have evaporated before",
 "reason": "EP parked as not release-ready. EP message projection is unstable: a truncated per-factor search projects an ESS=1 posterior with zero weighted variance, which EP feeds back as a delta-function prior. See PyAutoFit #1332 F10 and autofit_workspace_test graphical/ep.py.",
 "repo": "autofit_workspace"
}
```

Paths: `features/expectation_propagation.py`, `no_run.yaml`

**Tier.** `Consequence: judge` is this finding's floor; never lower it.

Never: release, rehearse, dispatch a release or build workflow, force, or add a quarantine entry. A fix in a repo whose `main` CI is red needs the human's corrective exception to ship (AUTONOMY.md).

<!-- maint-key: no_run:autofit_workspace/features/expectation_propagation.py -->
<!-- filed 2026-12-10 by the maintenance writer (PyAutoBrain#733) -->
