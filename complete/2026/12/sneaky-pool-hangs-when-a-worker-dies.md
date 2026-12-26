- completed: 2026-12-26
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1901
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/667

One of five changes in PyAutoFit#1901, merged on 2026-12-26 on the human's word in chat. Its pending release is tracked in `emcee-and-zeus-stop-early-on-resume.md`.

- **Witness met:** with one of two workers killed, `SneakyPool.map` raises a `JobError` with the exit code, 2.5 s after the fit starts. The cost is about 20 microseconds per result.
- A result that cannot be pickled also raises instead of hanging.
- **Still hangs, not filed:** a job that cannot be pickled, and a worker killed part way through sending a result larger than about 64 KB.
- **Filed:** Zeus and Dynesty have their own version of this fault, `draft/bug/autofit/zeus_and_dynesty_hang_forever_when_a.md`.

## Original prompt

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
