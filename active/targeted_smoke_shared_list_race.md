# Heart: concurrent targeted smoke runs overwrite each other's script list and can pass on the wrong scripts

Type: bug
Target: PyAutoHeart
Repos:
- PyAutoHeart
Difficulty: small
Autonomy: supervised
Priority: high
Status: active
Filed: 2026-12-16
Issued: 2026-12-16
Consequence: judge
Witness: a test in which two overlapping `smoke --targeted` runs of one workspace each run exactly their own selection (it fails on the code before the fix), and a test in which a runner that reports different scripts from those selected makes the run exit non-zero
Review-minutes: 10
Lane: local-dev

## Request (verbatim)

Fix a race in PyAutoHeart's targeted smoke runs. Use the normal start_dev bug route in `~/Code/PyAutoLabs/AGENTS.md`: Mind prompt, claim check, plan, wait for the human's approval, then a task worktree. Do not edit the shared checkout directly.

The bug, in `organs/PyAutoHeart/heart/smoke.py` (`main`, around line 1202): `pyauto-heart smoke --targeted` writes the selected scripts to `<state_root>/smoke-runtime/<workspace key>/targeted_smoke_tests.txt`, which is the same path for every run. If two sessions run targeted smoke tests at the same time, one overwrites the other's list. The affected run then tests the wrong scripts and can still exit 0.

Observed on 2026-12-16: a run selected 19 `autolens_test` scripts, then printed "Running 3 listed scripts" and ran 3, including `imaging/jax_likelihood/smbh.py`, which it had not selected. It exited 0.

Fix: give each run its own list file. Also make a run fail clearly if the number or names of the scripts that ran differ from those it selected. Check whether anything else under `smoke-runtime` or the workspace `test-results/targeted/` folder is shared between concurrent runs in the same way, and say what you find in the plan.

Done means: a test shows two overlapping targeted runs each keep their own list, another shows that a mismatch fails the run, the PyAutoHeart tests pass, and a PR is open for the human to merge.

Found while smoke testing PyAutoLabs/PyAutoLens#929.
