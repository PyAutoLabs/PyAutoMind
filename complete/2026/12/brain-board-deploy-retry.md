## brain-board-deploy-retry
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/850
- completed: 2026-12-10
- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/851
- merge: human-typed /prm, merge commit fbf1636f5f; shipped by shift worker 2026-12-10-pm (decide-and-flag)

Summary:
- Brain Board scheduled run failed 4 of its last 8 on `main`: `deploy-pages@v4` reported `Found 0 artifact(s)` 0.5 s after `upload-pages-artifact` finalized (upstream actions/deploy-pages#458, a listing lag, not a missing upload).
- `.github/workflows/brain_board.yml` only: first `deploy-pages` has `continue-on-error: true`; on failure wait 30 s and run `deploy-pages` again (second failure fails the job); environment url falls back to the retry step's `page_url`.
- Decisions: retry rather than v5 or a job split (both fail the same way upstream); Brain only — the other 14 organ Pages workflows on `deploy-pages@v4` share the exposure and have their own maint drafts (Eyes, Insight, Memory).
- Gates: `tests/test_hygiene_ledger.py` 42 passed; targeted smoke selected nothing; tenant firewall OK; review CLEAN.
- Post-merge witness still to observe: the next Brain Board run green and `ci:PyAutoBrain:Brain Board` absent or green on a fresh Heart board read; a log showing `deployment_retry` succeeding proves the retry path.

## Original prompt

# Maintenance: [red] ci_status: PyAutoBrain/workflows/Brain Board — failure

Type: maintenance
Target: pyautobrain
Repos:
- PyAutoBrain
Difficulty: small
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-12-10
Consequence: judge
Witness: the key is absent, or green, on a fresh Heart board read
Review-minutes: 9
Lane: any
Unattended: ready
Source-key: ci:PyAutoBrain:Brain Board

**Re-check first.** Filed from the `monitoring` source (published board, 0.6 h old). Before any work, re-read the Heart board (`batch maintain --dry-run --sources monitoring`): if the key is absent or green, close this draft as already fixed and stop.

Finding (`monitoring`, key `ci:PyAutoBrain:Brain Board`):
> [red] ci_status: PyAutoBrain/workflows/Brain Board — failure

Evidence:
```json
{
 "detail": {
  "conclusion": "failure",
  "created_at": "2026-12-09T19:13:46Z",
  "head_sha": "194e1eb",
  "on_head": false,
  "status": "completed",
  "url": "https://api.github.com/repos/PyAutoLabs/PyAutoBrain/actions/runs/48383361918"
 },
 "family": "ci_status",
 "fresh": true,
 "id": "ci_status:PyAutoBrain/workflows/Brain Board:",
 "observed_at": "2026-12-10T16:15:42+00:00",
 "source": "snapshot.ci_status:PyAutoBrain/workflows/Brain Board",
 "status": "red"
}
```

Paths: `workflows/Brain Board`

**Tier.** `Consequence: judge` is this finding's floor; never lower it.

Never: release, rehearse, dispatch a release or build workflow, force, or add a quarantine entry. A fix in a repo whose `main` CI is red needs the human's corrective exception to ship (AUTONOMY.md).

<!-- maint-key: ci:PyAutoBrain:Brain Board -->
<!-- filed 2026-12-10 by the maintenance writer (PyAutoBrain#733) -->
