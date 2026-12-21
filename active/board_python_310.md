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
