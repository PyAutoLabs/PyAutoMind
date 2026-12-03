# Maintenance: [noise] DeprecationWarning from multiprocessing.popen_fork (PyAutoFit, third-party, 652 re

Type: maintenance
Target: autofit
Repos:
- PyAutoFit
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-12-03
Consequence: judge
Witness: the key is absent from the next `main` run's `cli_noise.json` (Heart's `performance.noise` block, with the repo read and not over the published cut); the PR's own CI leg's `cli_noise.json` is the proof
Review-minutes: 9
Lane: local-dev
Unattended: ready
Source-key: noise:PyAutoFit:DeprecationWarning:multiprocessing.popen_fork:This process (pid=<n>) is multi-threaded, use of fork() may lead to deadlocks in the child.

**Re-check first.** Filed from the `noise` source (published board, 2.1 h old). Before any work, re-read the Heart board (`batch maintain --dry-run --sources noise`). Close this draft as already fixed only when the key is gone AND its repo is fully covered: in `repos_read`, not named on the read line's "not covered" (missing, a leg missing, a plugin error) or "over the top-N cut" lists. If the repo is named there, the key's state is unknown: never close it by hand; check the repo's newest main `cli_noise.json` artifact before any edit. Then reproduce: run the named test (`first_nodeid`) with `-W default` and find the call site.

Finding (`noise`, key `noise:PyAutoFit:DeprecationWarning:multiprocessing.popen_fork:This process (pid=<n>) is multi-threaded, use of fork() may lead to deadlocks in the child.`):
> [noise] DeprecationWarning from multiprocessing.popen_fork (PyAutoFit, third-party, 652 records): This process (pid=<n>) is multi-threaded, use of fork() may lead to deadlocks in the child.

**Action.** Fix the call site that emits it (or the deprecated call it warns about), so the warning or log line no longer fires; where it cannot be fixed here (a third-party library's own warning), add one narrow `filterwarnings` entry matching this message and module, with a written reason beside it. Never silence a whole category or module, and never drop a test to quiet it.

Evidence:
```json
{
 "action": "fix the call site that emits it (or the deprecated call it warns about), so the warning or log line no longer fires; where it cannot be fixed here (a third-party library's own warning), add one narrow `filterwarnings` entry matching this message and module, with a written reason beside it. Never silence a whole category or module, and never drop a test to quiet it",
 "count": 652,
 "first_nodeid": "test_autofit/mcp/test_mcp_tools.py::test_list_searches",
 "kind": "warning",
 "legs": {
  "unit/3.12": 326,
  "unit/3.13": 326
 },
 "module": "multiprocessing.popen_fork",
 "msg": "This process (pid=<n>) is multi-threaded, use of fork() may lead to deadlocks in the child.",
 "observed_at": "2026-12-03T10:57:07+00:00",
 "origin": "third_party",
 "run_urls": [
  "https://github.com/PyAutoLabs/PyAutoFit/actions/runs/46636371503"
 ],
 "warncls": "DeprecationWarning"
}
```

**Tier.** `Consequence: judge` is this finding's floor; never lower it.

Never: release, rehearse, dispatch a release or build workflow, force, or add a quarantine entry. A fix in a repo whose `main` CI is red needs the human's corrective exception to ship (AUTONOMY.md).

<!-- maint-key: noise:PyAutoFit:DeprecationWarning:multiprocessing.popen_fork:This process (pid=<n>) is multi-threaded, use of fork() may lead to deadlocks in the child. -->
<!-- filed 2026-12-03 by the maintenance writer (PyAutoBrain#733) -->
