EP tutorial factor searches converge, so `graphical/ep.py` comes off `no_run`.

- `scripts/graphical/ep.py`: per-factor `DynestyStatic` now `nlive=50, dlogz=0.5`, no `maxcall`/`maxiter`
  cap (was `nlive=300, dlogz=1e-4, maxcall=maxiter=1000`).
- `config/build/no_run.yaml`: the `graphical/ep.py` NEEDS_FIX line removed; the three sibling `ep_*`
  entries stay.

Why: the capped searches stopped long before converging, so each factor projected a near-delta message
fed back as the next prior (23 real runs on main: every run hit divide-by-zero precision six times with a
degenerate posterior). Decision taken: changed the tutorial's search budget rather than just un-parking a
meaningless fit; real runs now take 18–85 s. The library-side zero-variance projection guard is not fixed
here; it stays with PyAutoFit#1332 / #1338.

CI green. Merged by the human's /prm, 2026-12-18.

- issue: https://github.com/PyAutoLabs/autofit_workspace_test/issues/126
- workspace-pr: https://github.com/PyAutoLabs/autofit_workspace_test/pull/127

## Original prompt

# Maintenance: NEEDS_FIX since 2026-08-03: EP not release-ready: the per-factor searches are truncated (m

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
Issued: 2026-12-18
Verified: 2026-12-18 c82370da (autofit_workspace_test)
Source-key: no_run:autofit_workspace_test/graphical/ep.py

**Re-check first.** Filed from the `census` source (board census rows, 0.1 h old). Before any work, re-read the no-run census (`batch maintain --dry-run --sources census`) and the repo's `no_run.yaml`: if the entry is gone, close this draft as already fixed and stop.

Finding (`census`, key `no_run:autofit_workspace_test/graphical/ep.py`):
> NEEDS_FIX since 2026-08-03: EP not release-ready: the per-factor searches are truncated (maxcall/maxiter=1000), so each search projects an ESS=1 posterior whose weighted variance is exactly 0; EP feeds that back as a delta-function prior, and the next cycle's initializer raises InitializerException. Intermittent - broke the 2026-08-03 nightly integrate. See PyAutoFit #1332 F10.

Evidence:
```json
{
 "date": "2026-08-03",
 "entry": "graphical/ep.py",
 "marker": "NEEDS_FIX",
 "measured": false,
 "prompt": "Use the bug skill. no_run: autofit_workspace_test graphical/ep.py NEEDS_FIX since 2026-08-03 \u2014 EP not release-ready: the per-factor searches are truncated (maxcall/maxiter=1000), so each search projects an ESS=1 pos. Reproduce before fixing: stale markers have evaporated before",
 "reason": "EP not release-ready: the per-factor searches are truncated (maxcall/maxiter=1000), so each search projects an ESS=1 posterior whose weighted variance is exactly 0; EP feeds that back as a delta-function prior, and the next cycle's initializer raises InitializerException. Intermittent - broke the 2026-08-03 nightly integrate. See PyAutoFit #1332 F10.",
 "repo": "autofit_workspace_test"
}
```

Paths: `graphical/ep.py`, `no_run.yaml`

**Tier.** `Consequence: judge` is this finding's floor; never lower it.

Never: release, rehearse, dispatch a release or build workflow, force, or add a quarantine entry. A fix in a repo whose `main` CI is red needs the human's corrective exception to ship (AUTONOMY.md).

<!-- maint-key: no_run:autofit_workspace_test/graphical/ep.py -->
<!-- filed 2026-12-18 by the maintenance writer (PyAutoBrain#733) -->
