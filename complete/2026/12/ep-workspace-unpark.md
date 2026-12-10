## ep-workspace-unpark
- issue: https://github.com/PyAutoLabs/autofit_workspace/issues/187
- completed: 2026-12-10
- workspace-pr: https://github.com/PyAutoLabs/autofit_workspace/pull/188
- merge: human-typed /prm, merge commit 0ee370fdb1; shipped by shift worker 2026-12-10-pm (decision-taken)

Summary:
- Removed `features/expectation_propagation.py # NEEDS_FIX 2026-08-03` from `autofit_workspace/config/build/no_run.yaml`; smoke, CI and release validation run the EP feature script again.
- Safe because PyAutoFit's `factor_step` now catches a failed projection, reverts the factor and logs STALE FACTORS (PyAutoFit#1653, #1571, #1579), so the delta-prior `InitializerException` (PyAutoFit#1332 F10) no longer reproduces: smoke profile exit 0 in 12 s; release profile (test mode 1) exit 0 x5; full fidelity exit 0 in 80 s, shared centre 49.997 +/- 0.004.
- Decision taken: under release test mode 1, 4 of 5 runs have a collapsed posterior (std ~1e-7, STALE FACTORS) — the `maxcall=1` delta-function case, now recovered rather than fatal. Not judged a reason to stay parked.
- Out of scope, still open: the four `autofit_workspace_test` `graphical/ep*.py` NEEDS_FIX entries and PyAutoFit#1332.
- Gates: witness (entry gone, script exits 0 under `profile_smoke.yaml` within 300 s); targeted smoke import check PASS; navigator current; review CLEAN.

## Original prompt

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
