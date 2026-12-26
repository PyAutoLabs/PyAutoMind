# SneakyPool.map waits forever when a worker process dies

Type: bug
Target: PyAutoFit
Repos:
- PyAutoFit
Themes:
- sampler
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: killing one SneakyPool worker during `map` raises a clear error within a few seconds; a healthy map is unchanged and not measurably slower.
Review-minutes: 10
Unattended: ready
Lane: any
Filed: 2026-12-26

`SneakyPool.map` (`autofit/non_linear/parallel/sneaky.py:291`) reads each worker's queue with a blocking `queue.get()` and never checks the worker is alive. If a worker is killed, for example when a cluster job runs out of memory, the fit hangs until the job's time limit.

Reproduced on `main` (13fa2013ce91): with two workers, one was killed during `map`; the call was still blocked after 20 seconds. The shift's reviewer saw the same when a result cannot be pickled, using stubbed imports.

It affects multi-core Emcee and multi-core starting points. Nautilus (b309d158c) and `Process.run_jobs` (bf1e0fd0c) already have a guard for this. By reading only, the plain pools used by Dynesty and Zeus have none.

Source: cloud Remodelling shift, 2026-12-26; filed at the human's request.
