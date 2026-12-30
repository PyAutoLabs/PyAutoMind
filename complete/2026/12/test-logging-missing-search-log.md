- completed: 2026-12-30
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1919
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/677
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1919

Cloud Growth shift of 2026-12-29. Merged on the human's command in chat ("Merge last night prs").

- **What changed:** A finished test worker no longer deletes the logs of the others.

## Original prompt

# test_logging failed once in CI because search.log did not exist

Type: test
Target: PyAutoFit
Repos:
- PyAutoFit
Difficulty: small
Autonomy: supervised
Priority: low
Status: formalised
Consequence: notify
Witness: the cause of the missing `search.log` is named and a test which reproduces it passes 100 of 100 times, or the prompt is closed because it did not happen again in 60 days of CI.
Review-minutes: 0
Unattended: ready
Lane: any

test_logging failed once in CI because search.log did not exist

`test_autofit/non_linear/search/test_logging.py::test_logging` failed once, in the job without JAX of the first commit of PyAutoFit#1916 (`864ef3f98`, 2026-12-29, Python 3.13, four pytest-xdist workers, `--dist loadfile`): after the fit `search.log` was not in the output folder. The captured log is the same as that of a run which passes, so the fit ran to its end.

Not found in the failed CI runs from 10 December on which were searched (at most the newest 45). It passed in the next CI run, in three local runs of the whole suite, and 9 times after the new tests of that pull request.

Ruled out: another test leaving `search_log` switched off (a probe before every test of one whole run always read `True`); `logging.disable`; the finalizer of `TemporaryExtraction`, which only deletes its own temporary folder.

Not ruled out: `configure_handler` (`autofit/non_linear/search/runtime.py`) runs the fit without a log file, and says nothing, if an `AttributeError` is raised while it opens the file. Something could also delete the file during the fit. Start with a warning in that `except`, so that the next failure names its cause.

<!-- formalised by the Intake (Conception) Agent on 2026-12-29 from file:/home/user/shift/scratch/pr/log.md -->
