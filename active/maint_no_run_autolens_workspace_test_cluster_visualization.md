# Maintenance: SLOW since 2026-07-21: passes in 200.11s under its 300s cap (measured 2026-12-06)

Type: maintenance
Target: autolens_workspace_test
Repos:
- autolens_workspace_test
Difficulty: small
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-12-10
Consequence: glance
Witness: the entry is gone from the repo's no_run.yaml and the script passes under the smoke cap
Review-minutes: 2
Lane: local-dev
Unattended: ready
Verified: 2026-12-10 276e6d97 (autolens_workspace_test)
Source-key: no_run:autolens_workspace_test/cluster/visualization

**Re-check first.** Filed from the `census` source (board census rows, 0.6 h old). Before any work, re-read the no-run census (`batch maintain --dry-run --sources census`) and the repo's `no_run.yaml`: if the entry is gone, close this draft as already fixed and stop.

Finding (`census`, key `no_run:autolens_workspace_test/cluster/visualization`):
> SLOW since 2026-07-21: passes in 200.11s under its 300s cap (measured 2026-12-06)

**Action.** Remove the script's `no_run.yaml` line only (no other change). Cite the census row's `run_url` (the weekly retime run that measured the pass under the cap) in the PR body as the evidence; a workspace PR's CI may not run a script absent from `smoke_tests.txt`, so where the PR's own smoke run does run it, it must also pass under the cap.

Evidence:
```json
{
 "cap_s": 300.0,
 "date": "2026-07-21",
 "entry": "cluster/visualization",
 "env_profile": "profile_smoke.yaml",
 "exit_code": 0,
 "marker": "SLOW",
 "measured": true,
 "measured_at": "2026-12-06T10:26:35Z",
 "passed": true,
 "prompt": "Use the bug skill. no_run: autolens_workspace_test cluster/visualization SLOW since 2026-07-21 \u2014 per-plane critical-curve + caustic computation on the required full-extent 250x250 viz_grid (multi-plane marching square",
 "reason": "per-plane critical-curve + caustic computation on the required full-extent 250x250 viz_grid (multi-plane marching squares) totals ~580s, over the 300s cap; same perf family as the modeling_visualization_jit scripts. Curves DO recover (plane-1 7 CC, plane-2 1 CC at full data) and the per-plane physics assertion passes \u2014 this is NOT the mislabelled \"#1280 zero_contour algorithmic regression\", which does not reproduce. profile_smoke.yaml unsets FAST_PLOTS/SMALL_DATASETS so it runs green in manual/full runs.",
 "repo": "autolens_workspace_test",
 "run_url": "https://github.com/PyAutoLabs/PyAutoHeart/actions/runs/47638029012",
 "seconds": 200.11,
 "status": "passed"
}
```

Paths: `cluster/visualization`, `no_run.yaml`

**Tier rule (Phase 14.1).** `Consequence: glance` is this finding's floor and holds only while the fix stays on its own surface (`no_run.yaml` in autolens_workspace_test). If your diff touches anything other than `no_run.yaml` (the script itself, a library, a config or a workflow), raise `Consequence:` to `judge` before shipping and say why in the PR; never lower it.

Never: release, rehearse, dispatch a release or build workflow, force, or add a quarantine entry. A fix in a repo whose `main` CI is red needs the human's corrective exception to ship (AUTONOMY.md).

<!-- maint-key: no_run:autolens_workspace_test/cluster/visualization -->
<!-- filed 2026-12-10 by the maintenance writer (PyAutoBrain#733) -->
