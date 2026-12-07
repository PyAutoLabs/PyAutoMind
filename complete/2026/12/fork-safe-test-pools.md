## fork-safe-test-pools
- issue: https://github.com/PyAutoLabs/PyAutoFit/issues/1828
- completed: 2026-12-07
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1829
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1829

- PyAutoFit unit tests no longer fork the pytest process after JAX has started (the cause of the PyAutoFit#1827 3.12 CI hang). Full suite 4,440 passed; popen_fork multi-threaded warnings 120 -> 0 (1,896 before #1827). Test-only.
- New `fresh_interpreter` fixture (`test_autofit/conftest.py`): runs a function in a spawned interpreter, re-raises its traceback, fails at once with the exit code if the child dies, and SIGKILLs a hung child's process group (os.setsid in the child), plus `process.kill()` for a child that hung before setsid.
- Fork-based subjects (SneakyPool, Process job pool, the unpicklable Nautilus likelihood) run through it; the crash/restore and Nautilus pool tests use `forkserver`; `test_fit_context` uses a serial initializer; the `test_mcp_tools` module fixture passes `number_of_cores=1` (module-scoped fixtures run before the autouse `one_detected_core` patch).
- Trap: two pytest runs in one worktree collide on `test_autofit/output` and fail aggregator/dynesty tests spuriously. Run the full suite alone.
- Left: fork warnings inside the fresh interpreters come from the library's own threads (multiprocessing queue feeder, `autofit-status`, tqdm), not JAX. A library change, not filed. Python 3.14's forkserver default is noted in the prompt.
- Gates: --auto supervised; review FINDINGS x2 -> CLEAN; smoke targeted import check; Heart dev GREEN; CI GREEN on d5c50899. Merged by human /prm 2026-12-07 (0c52ec05).

## Original prompt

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
Issue: https://github.com/PyAutoLabs/PyAutoFit/issues/1828
Issued: 2026-12-07
Consequence: judge
Witness: the key is absent from the next `main` run's `cli_noise.json` (Heart's `performance.noise` block, with the repo read and not over the published cut); the PR's own CI leg's `cli_noise.json` is the proof
Review-minutes: 9
Lane: local-dev
Unattended: ready
Source-key: noise:PyAutoFit:DeprecationWarning:multiprocessing.popen_fork:This process (pid=<n>) is multi-threaded, use of fork() may lead to deadlocks in the child.

**Re-check first.** Filed from the `noise` source (published board, 2.1 h old). Before any work, re-read the Heart board (`batch maintain --dry-run --sources noise`). Close this draft as already fixed only when the key is gone AND its repo is fully covered: in `repos_read`, not named on the read line's "not covered" (missing, a leg missing, a plugin error) or "over the top-N cut" lists. If the repo is named there, the key's state is unknown: never close it by hand; check the repo's newest main `cli_noise.json` artifact before any edit. Then reproduce: run the named test (`first_nodeid`) with `-W default` and find the call site.

Finding (`noise`, key `noise:PyAutoFit:DeprecationWarning:multiprocessing.popen_fork:This process (pid=<n>) is multi-threaded, use of fork() may lead to deadlocks in the child.`):
> [noise] DeprecationWarning from multiprocessing.popen_fork (PyAutoFit, third-party, 652 records): This process (pid=<n>) is multi-threaded, use of fork() may lead to deadlocks in the child.

**Update 2026-12-07: this warning is a real hang risk; do not filter it.** One of these forks deadlocked
the Python 3.12 unit leg of PyAutoFit#1827 for over 45 minutes, in `test_autofit/non_linear/paths/test_artefact_integrity.py`.
The cause: by the time most search tests run, the pytest process has started JAX, which runs threads. A child
forked from a threaded process can inherit a lock that no thread will ever release. Each fork is a small chance of a
hung CI run. The `filterwarnings` route in the generic action below would hide the symptom and keep the hang, so
it is ruled out here.

- **Done already (PyAutoFit#1827, merged 2026-12-07):** the autouse fixture `one_detected_core` in
  `test_autofit/conftest.py` makes `number_of_cores="auto"` resolve to 1 core. Local full suite: fork warnings fell
  from 1,896 to 120, and suite time fell from 11m43s to 9m37s. The 652 records above predate this, so re-measure
  first.
- **What is left:** tests that fork on purpose (origin/main, 2026-12-07):
  - Real pools: `test_nautilus.py` (`get_context("fork").Pool` at lines ~366, ~449, ~503) and
    `test_artefact_integrity.py` (`get_context("fork")` at ~95 and ~221).
  - Searches built with `number_of_cores` of 2 or more: `test_emcee.py`, `test_zeus.py`, `test_lbfgs.py`,
    `test_dynesty.py`, `test_dynesty_single_core_sentinel.py`, `test_nss/test_search.py`, `test_abstract_search.py`
    and `graphical/test_ep_no_multiprocessing.py`. Some of these may only build the search or use a stub pool, so
    check which ones actually fork.
  - The noise board's `first_nodeid` is `test_mcp_tools.py::test_list_searches`, which is not in the list above.
    Find out what forks there.
  - `conftest.py` line 18 forces `fork` on macOS only. Linux already forks by default on 3.12/3.13.

**Action.** Make the remaining forks safe without losing what each test checks. Decide per test:
1. **Test only the wiring?** Use a stub or recording pool, as `test_dynesty_single_core_sentinel.py` and parts of
   `test_nautilus.py` already do, so nothing forks.
2. **Needs real worker processes?** Fork before JAX has started, or not at all. One option: run these tests in a
   fresh subprocess or a separate pytest step, but first check whether importing `autofit` starts JAX. Another:
   use the `forkserver` or `spawn` context, checking that the test's objects pickle and that run time stays
   reasonable.
3. Never drop a test or weaken an assertion to stop the warning, and never add `filterwarnings` for this message.

Done when a full local suite run shows no `popen_fork` multi-threaded warnings, or each one left has a written reason
it is safe (the child never touches JAX and the parent has no JAX threads yet). The witness above still applies.

Out of scope, note only: Python 3.14 changes the Linux default start method to `forkserver`. Whether the library's
own pools (Nautilus `_LikelihoodWorkerPool`, Dynesty, Emcee) should pick a start method explicitly is a separate
library question; file it as its own draft if the test work shows it matters.

Generic action from the writer, kept for the record (its `filterwarnings` route is ruled out above):
Fix the call site that emits it (or the deprecated call it warns about), so the warning or log line no longer fires; where it cannot be fixed here (a third-party library's own warning), add one narrow `filterwarnings` entry matching this message and module, with a written reason beside it. Never silence a whole category or module, and never drop a test to quiet it.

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
