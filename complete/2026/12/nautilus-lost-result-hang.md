- completed: 2026-12-29
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1916
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/670 (follow-up)
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1916

Merged on the human's command in chat.

- **Cause:** an exception which cannot be unpickled ends the thread which receives the results of the pool, while every worker is alive, so `_LikelihoodWorkerPool.map` waited forever.
- **Second cause, found in the same loop:** a `multiprocessing.TimeoutError` of the likelihood was taken for a result which is not ready yet.
- **Fix:** the loop waits as `WatchedPool.map` does and shares its check for lost results. The fit raises a `JobError`, or the `TimeoutError`. The `SearchException` for a dead worker is unchanged.
- **Evidence:** both hang on `main` in a test with real two-core fits. With the fix 20 of 20 fits raise the `JobError`. A seeded fit is identical to `main`.
- **Left:** `test_logging` failed once in CI on the first commit and the cause was not found: `draft/test/autofit/test_logging_failed_once_in_ci_because.md`. PyAutoFit#1892 conflicts with this and with PyAutoFit#1915; the pull requests say how to resolve it.
- **Review:** by a separate agent, nothing blocking. It found one inaccurate phrase in the error message, which is fixed.

## Original prompt

# A Nautilus fit on several cores waits forever if the likelihood raises…

Type: bug
Target: PyAutoFit
Repos:
- PyAutoFit
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: a Nautilus fit on two cores whose likelihood raises an exception that cannot be unpickled raises a clear error within seconds, in 20 of 20 runs, and the existing tests for dead workers pass unchanged.
Review-minutes: 9
Unattended: ready
Lane: any

A Nautilus fit on several cores waits forever if the likelihood raises an exception that cannot be unpickled

`multiprocessing.Pool` sends an exception of a worker back pickled. If it cannot be unpickled in the main process (e.g. a class whose `__init__(self, a, b)` calls `super().__init__("text")`), the thread which receives the results ends, and `Pool.map` never returns. Every worker is alive, so `_LikelihoodWorkerPool._check_workers_alive` finds nothing wrong.

Measured on main at c58b56f71, two cores: Nautilus had not ended after 35 s and was killed. The pool of Dynesty and Zeus does not have this fault: `WatchedPool.map` also calls `_check_results_received`, which raises a clear `JobError` (tested in `test_autofit/non_linear/test_watched_pool.py`).

Suggested fix: after PyAutoFit#1915 the pool inside `_LikelihoodWorkerPool` is a `WatchedPool`, so `_LikelihoodWorkerPool.map` can call `self._pool._check_results_received(result)` when it checks its workers, or be built on `WatchedPool.map`. Keep the `SearchException` for dead workers, which names the exit codes. PyAutoFit#1892 moves this code to `_LikelihoodWorkerPool._map`, for which the same change works.

Found by the review of PyAutoFit#1915.

<!-- formalised by the Intake (Conception) Agent on 2026-12-29 from file:/home/user/shift/scratch/pr/nau.md -->
