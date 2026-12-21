# The Brain board does not run on Python 3.10

Shipped 2026-12-21 under a human `/prm`: PyAutoBrain#901. Issue: PyAutoBrain#899.

- `board/_homeostasis_activity.py` nested double quotes in an f-string (3.12 syntax, from #894), so `pyauto-brain board` failed wherever `python3` is 3.10. The link is now built on its own line.
- New CI job `compiles-on-3-10` compiles every tracked Python file on 3.10. The same command fails on the old line.
- Evidence: 4366 tests passed locally with the system 3.10 running the command-line tools; CI green.
- Trap: the suite runs under the venv's Python but starts `bin/pyauto-brain` with the first `python3` on the path, so a local failure can depend on the interpreter alone.

## Original prompt

# The Brain board does not run on Python 3.10

Type: bug
Target: PyAutoBrain
Repos:
- PyAutoBrain
Themes:
- mind-workflow
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: the system python3 (3.10) compiles every tracked file and the four board test files pass under it.
Review-minutes: 10
Unattended: ready
Lane: any

Found while testing PyAutoBrain#897. `board/_homeostasis_activity.py:737` nests double quotes in an f-string (Python 3.12 syntax). Change the quotes and add a CI job that compiles every file on 3.10. Plan and evidence: PyAutoBrain#899.
