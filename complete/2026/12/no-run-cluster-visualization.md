## no-run-cluster-visualization
- issue: https://github.com/PyAutoLabs/autolens_workspace_test/issues/384
- completed: 2026-12-10
- workspace-pr: https://github.com/PyAutoLabs/autolens_workspace_test/pull/385
- merge: human-typed /prm, merge commit 687f55fcbd; shipped by shift worker 2026-12-10-pm (decision-taken)
- tier: glance (declared; diff stayed on `no_run.yaml`); shadow row not written at close-out — the /prm close-out worker could not ask the human the merged-unchanged question, so it is appended separately

Summary:
- Removed the stale `cluster/visualization` SLOW entry from `autolens_workspace_test/config/build/no_run.yaml` (one line); `scripts/cluster/visualization.py` is back in coverage.
- Evidence: PyAutoHeart No-Run Retime run 47638029012 (2026-12-06, released 2026.12.3.1 stack) PASS 200.1s vs the 300s cap (original reason ~580s).
- Decision taken: the local laptop witness hit the 300s cap (exit 124) under shift load; the measured laptop/CI ratio 2–2.6x accounts for it. Margin ~100s from one CI sample — if the mega/release sweep trips the cap, restore the entry.
- Gates: targeted smoke import check PASS; review CLEAN; `smoke_tests.txt` does not list the script, so PR CI did not run it.

## Original prompt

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
