Retired as covered at the /prm close-out of `ep-conformance-stale-known-failure`, 2026-12-19.

The red `PyAutoHeart/workflows/Workspace Smoke` run (actions run 50264623743, 2026-12-18) is the
nightly whose `autofit_test` graphical leg failed on `scripts/graphical/ep_conformance/ep_laplace.py`
(`EP CONFORMANCE: FAIL (18/20)`), a downstream red with no PyAutoHeart fault. The maintenance verdict
posted on it: "downstream red, fixed by the named task". That task,
autofit_workspace_test#131, merged on 2026-12-19 (`PASS (20/20)`). Its Witness (the key absent or green
on a fresh Heart board read) is met at the next Workspace Smoke run.

- covered-by: complete/2026/12/ep-conformance-stale-known-failure.md
- workspace-pr: https://github.com/PyAutoLabs/autofit_workspace_test/pull/131

## Original prompt

# Maintenance: [red] ci_status: PyAutoHeart/workflows/Workspace Smoke — failure

Type: maintenance
Target: pyautoheart
Repos:
- PyAutoHeart
Difficulty: small
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-12-18
Consequence: judge
Witness: the key is absent, or green, on a fresh Heart board read
Review-minutes: 9
Lane: any
Unattended: ready
Source-key: ci:PyAutoHeart:Workspace Smoke

**Re-check first.** Filed from the `monitoring` source (published board, 0.8 h old). Before any work, re-read the Heart board (`batch maintain --dry-run --sources monitoring`): if the key is absent or green, close this draft as already fixed and stop.

Finding (`monitoring`, key `ci:PyAutoHeart:Workspace Smoke`):
> [red] ci_status: PyAutoHeart/workflows/Workspace Smoke — failure

Evidence:
```json
{
 "detail": {
  "conclusion": "failure",
  "created_at": "2026-12-18T09:16:50Z",
  "head_sha": "9f0f3cf",
  "on_head": false,
  "status": "completed",
  "url": "https://api.github.com/repos/PyAutoLabs/PyAutoHeart/actions/runs/50264623743"
 },
 "family": "ci_status",
 "fresh": true,
 "id": "ci_status:PyAutoHeart/workflows/Workspace Smoke:",
 "observed_at": "2026-12-18T13:33:09+00:00",
 "source": "snapshot.ci_status:PyAutoHeart/workflows/Workspace Smoke",
 "status": "red"
}
```

Paths: `workflows/Workspace Smoke`

**Tier.** `Consequence: judge` is this finding's floor; never lower it.

Never: release, rehearse, dispatch a release or build workflow, force, or add a quarantine entry. A fix in a repo whose `main` CI is red needs the human's corrective exception to ship (AUTONOMY.md).

<!-- maint-key: ci:PyAutoHeart:Workspace Smoke -->
<!-- filed 2026-12-18 by the maintenance writer (PyAutoBrain#733) -->
