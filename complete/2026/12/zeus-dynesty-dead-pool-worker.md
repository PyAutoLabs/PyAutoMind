- completed: 2026-12-27
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1902
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/669
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1902

Cloud Growth shift of 2026-12-27. Merged on the human's approval in chat ("Yes do it all prm I approve").

- **What changed:** a killed Zeus or Dynesty pool worker stops the fit with an error (a2aee746f, 4725b454f, 714366f61).
- **Checked:** seeded samples match `main` on 1 and 2 cores.

## Original prompt

# Zeus and Dynesty hang forever when a pool worker is killed

Type: bug
Target: PyAutoFit
Repos:
- PyAutoFit
Themes:
- sampler
Difficulty: medium
Autonomy: supervised
Priority: high
Status: formalised
Filed: 2026-12-26
Consequence: judge
Witness: with number_of_cores=2, killing one worker with SIGKILL during a fit makes Zeus and Dynesty each raise a clear error naming the dead worker within a few seconds, and the process exits; a healthy seeded fit gives the same samples and is not measurably slower.
Review-minutes: 10
Unattended: ready
Lane: any

If one of the worker processes of a multi-core Zeus or Dynesty fit is killed, for example by the operating system when memory runs out, the fit never ends and never raises. A cluster job then sits idle until its time limit.

## Evidence

Reproduced for both searches on the growth-shift branch of PyAutoFit#1901, 2 cores, one worker killed with SIGKILL. That PR does not change the pools these two searches use.

- Zeus: stuck at step 5 of 60 until it was killed at 43 s.
- Dynesty: no progress for 20 s.
- While stuck, neither exits on SIGTERM; both needed SIGKILL. So a cluster's polite stop does not end them either.

## Cause

Both use a plain `multiprocessing` pool from `PoolFactory` (`autofit/non_linear/parallel/pool.py`). Python's `Pool` replaces a dead worker but never returns the job that worker was running, so `map` waits for ever.

## Suggested fix

Fix it once in the pool that `PoolFactory` hands out, not in each search: wait for the results in steps, and between them check whether a worker has died. The pool replaces dead workers in the background, so compare the worker pids with those at the start, not only the exit codes. Then stop the pool and raise `JobError` with the exit code, as PyAutoFit#1901 makes `SneakyPool` do and as Nautilus and `Process.run_jobs` already do.

Check every other search that uses `PoolFactory`. Check too that the pool can be stopped after the error without blocking in `join`.

## Related

- `draft/bug/autofit/pool_workers_inherit_the_fit_s_sigterm.md` is a different fault: a pool that misses a SIGTERM when it is stopped. It touches the same code and is blocked by PyAutoFit#1892.
- Best started after PyAutoFit#1901 merges, which has the matching fix for `SneakyPool`.

Source: cloud Growth shift 2026-12-26 (PyAutoMind#667); filed at the human's request.

<!-- formalised by the Intake (Conception) Agent on 2026-12-26 from file:/tmp/claude-0/s/260907122181/scratchpad/intake/pool.md -->
