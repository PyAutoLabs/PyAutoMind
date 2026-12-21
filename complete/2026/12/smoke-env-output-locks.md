## smoke-env-output-locks
- issue: https://github.com/PyAutoLabs/PyAutoHeart/issues/409
- completed: 2026-12-21
- library-pr: https://github.com/PyAutoLabs/PyAutoHeart/pull/410 (merged a676980c95)
- approved: shift brief 2026-12-21-pm; merged by human /prm ("Merge all green") 2026-12-21
- summary: Heart smoke runner locks the environment and output/ while a run uses them, so an env rebuild or output wipe cannot happen under a running smoke run. CI GREEN.

## Original prompt

# Heart: a smoke run can replace the environment, or wipe the output, that another run is using

Type: bug
Target: PyAutoHeart
Repos:
- PyAutoHeart
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-12-16
Consequence: judge
Witness: a test in which a second run needs to rebuild the environment while the first run's scripts are still going, and the first run's environment is untouched until it finishes; and a test in which a full run does not wipe `output/` while a targeted run of the same workspace is still running
Review-minutes: 15
Verified: 2026-12-21 30ec3365 (PyAutoHeart)
Lane: local-dev

Found by reading `heart/smoke.py` while fixing PyAutoHeart#402 (concurrent targeted runs sharing one script list). Neither case below has been observed; both follow from the code.

1. **Environment.** `prepare_environment` holds the `smoke-envs/<key>/.py3.X.lock` file lock only while it builds or checks the environment, and releases it before any script runs. A second run with `--rebuild`, a changed install fingerprint or a failed preflight then renames `py3.X` away, builds a new one at the same path and deletes the old one, while the first run is still importing from it. The first run could fail on imports, or finish on a mix of two environments.
2. **Output.** A full run calls `_wipe_output` on `<workspace>/output/` at its start. A targeted run in the same checkout may be writing there, or reading an earlier script's result.

**Possible fix:** hold a shared lock on the environment while scripts run and take it exclusively to rebuild; the same for the workspace's `output/`, per checkout. Decide whether a run that cannot get the exclusive lock waits or fails with a clear message. Waiting can be long: a full workspace run takes many minutes.

**Re-check first:** whether two sessions really run full and targeted smoke in the same checkout, or whether task worktrees already separate them (unclaimed workspaces are symlinks to the shared checkout, so they do not).
