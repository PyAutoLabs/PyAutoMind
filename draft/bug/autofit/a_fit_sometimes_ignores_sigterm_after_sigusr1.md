# A fit sometimes ignores SIGTERM after SIGUSR1 and runs to the end

Type: bug
Target: PyAutoFit
Repos:
- PyAutoFit
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: `test_sigusr1_then_sigterm_in_a_fitting_process` passes in 100 of 100 runs, and a new test in which SIGTERM comes inside a `__del__` exits with 143.
Review-minutes: 9
Unattended: ready
Lane: any

A batch scheduler sends SIGUSR1 as a warning and SIGTERM to stop a fit. If SIGTERM comes soon after SIGUSR1, the fit sometimes does not exit with 143. It runs on to the end and exits with 0.

## Evidence

- `test_autofit/non_linear/status/test_fit_status.py::test_sigusr1_then_sigterm_in_a_fitting_process` fails now and then on `main` at `bfd6a347e` (2 of 11 runs in a cloud container with other tests running) with `assert 0 == 143`.
- The status history of a failed run has `start`, `timeout_pending` (SIGUSR1), `timeout_pending` (SIGTERM) and then `completed` 23 s later. So the handler ran for SIGTERM and recorded it, and the `SystemExit` it raises (`autofit/non_linear/status/signals.py`) was lost.

- It also failed in the CI of PyAutoFit#1910 (two legs, and the Python 3.12 leg again in two re-runs, which blocks its merge) and PyAutoFit#1912 (one leg) on 2026-12-28, which change only `autofit/graphical` and the Gamma and Beta messages.

## Cause

The handler of SIGTERM raises `SystemExit` wherever the main thread is. If that is inside a `__del__`, Python prints the exception and drops it, and the fit goes on. The stderr of a failed run (1 of 312 runs with forked fits, 2026-12-28):

```
Exception ignored in: <function ZipFile.__del__ at 0x7f1a9bfbe8e0>
  File "autofit/non_linear/status/signals.py", line 80, in handler
    sys.exit(EXIT_SIGTERM)
SystemExit: 143
```

A `ZipFile` is deleted soon after SIGUSR1, probably by the checkpoint that its handler writes, and the test sends SIGTERM at that moment. The same can happen in a garbage collection callback.

## What to do

Do not depend on one exception. For instance, the handler also sets a flag that the next likelihood call checks and exits on. The new test can raise SIGTERM inside a `__del__`, which fails on `main` every time.

The test can also turn CI red by chance.

Source: full test runs for PyAutoFit#1908, 2026-12-28.

<!-- formalised by the Intake (Conception) Agent on 2026-12-28 from file:/home/user/shift/scratch/file5/sigterm.txt -->
