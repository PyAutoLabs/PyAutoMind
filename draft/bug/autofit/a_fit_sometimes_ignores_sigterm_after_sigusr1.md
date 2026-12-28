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
Witness: `test_sigusr1_then_sigterm_in_a_fitting_process` passes in 100 of 100 runs, and a new test sends SIGTERM while the handler of SIGUSR1 still runs.
Review-minutes: 9
Unattended: ready
Lane: any

A batch scheduler sends SIGUSR1 as a warning and SIGTERM to stop a fit. If SIGTERM comes soon after SIGUSR1, the fit sometimes does not exit with 143. It runs on to the end and exits with 0.

## Evidence

- `test_autofit/non_linear/status/test_fit_status.py::test_sigusr1_then_sigterm_in_a_fitting_process` fails now and then on `main` at `bfd6a347e` (2 of 11 runs in a cloud container with other tests running) with `assert 0 == 143`.
- The status history of a failed run has `start`, `timeout_pending` (SIGUSR1), `timeout_pending` (SIGTERM) and then `completed` 23 s later. So the handler ran for SIGTERM and recorded it, and the `SystemExit` it raises (`autofit/non_linear/status/signals.py`) was lost.

- It also failed in the CI of PyAutoFit#1910 (two legs) and PyAutoFit#1912 (one leg) on 2026-12-28, which change only `autofit/graphical` and the Gamma and Beta messages.

## Where to look

Not found yet. The test sends SIGTERM as soon as the state `timeout_pending` is on disk, so it can come while the handler of SIGUSR1 is still flushing the checkpoint or writing the record. Look for what swallows a `SystemExit` raised there.

The test can also turn CI red by chance.

Source: full test runs for PyAutoFit#1908, 2026-12-28.

<!-- formalised by the Intake (Conception) Agent on 2026-12-28 from file:/home/user/shift/scratch/file5/sigterm.txt -->
