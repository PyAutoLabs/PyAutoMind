`graphical/ep_deterministic.py` is off autofit_workspace_test's `config/build/no_run.yaml`.

It was parked on 2026-08-03 only "alongside graphical/ep.py", whose truncated Dynesty factor searches
projected zero-variance messages (PyAutoFit #1332 F10). `ep_deterministic.py` uses no sampler (exact
Gaussian factors plus `af.LaplaceOptimiser` on the deterministic `z = x + y` factor), so that
instability cannot reach it.

Witness held: the entry is gone and the script passes under the smoke cap (`PYAUTO_TEST_MODE=2`, about
1 s; also TEST_MODE 0 and 1). Eight repeat runs are bit-identical, and the result matches the closed
form (z mean 2.99875, variance 0.0099875). Independent Opus review CLEAN; Heart scoped GREEN. CI green.
Merged by the human's /prm, 2026-12-19 (Consequence judge).

- issue: https://github.com/PyAutoLabs/autofit_workspace_test/issues/128
- workspace-pr: https://github.com/PyAutoLabs/autofit_workspace_test/pull/130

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
Filed: 2026-12-18
Consequence: judge
Witness: the entry is gone from the repo's no_run.yaml and the script passes under the smoke cap
Review-minutes: 9
Lane: local-dev
Unattended: ready
Verified: 2026-12-18 5eb5e237 (autofit_workspace_test)
Source-key: no_run:autofit_workspace_test/graphical/ep_deterministic.py

**Re-check first.** Filed from the `census` source (board census rows, 0.8 h old). Before any work, re-read the no-run census (`batch maintain --dry-run --sources census`) and the repo's `no_run.yaml`: if the entry is gone, close this draft as already fixed and stop.

Finding (`census`, key `no_run:autofit_workspace_test/graphical/ep_deterministic.py`):
> NEEDS_FIX since 2026-08-03: EP parked as not release-ready alongside graphical/ep.py. Passes today, but shares the EP machinery whose message projection is unstable. See PyAutoFit #1332 F10.

Evidence:
```json
{
 "date": "2026-08-03",
 "entry": "graphical/ep_deterministic.py",
 "marker": "NEEDS_FIX",
 "measured": false,
 "prompt": "Use the bug skill. no_run: autofit_workspace_test graphical/ep_deterministic.py NEEDS_FIX since 2026-08-03 \u2014 EP parked as not release-ready alongside graphical/ep.py. Passes today, but shares the EP machinery whose message projec. Reproduce before fixing: stale markers have evaporated before",
 "reason": "EP parked as not release-ready alongside graphical/ep.py. Passes today, but shares the EP machinery whose message projection is unstable. See PyAutoFit #1332 F10.",
 "repo": "autofit_workspace_test"
}
```

Paths: `graphical/ep_deterministic.py`, `no_run.yaml`

**Tier.** `Consequence: judge` is this finding's floor; never lower it.

Never: release, rehearse, dispatch a release or build workflow, force, or add a quarantine entry. A fix in a repo whose `main` CI is red needs the human's corrective exception to ship (AUTONOMY.md).

<!-- maint-key: no_run:autofit_workspace_test/graphical/ep_deterministic.py -->
<!-- filed 2026-12-18 by the maintenance writer (PyAutoBrain#733) -->
