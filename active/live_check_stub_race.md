# Live-check test races a real-time stub worker against simulated ticks

Type: bug
Target: PyAutoBrain
Repos:
- PyAutoBrain
Themes:
- autonomy
- ci
Difficulty: small
Autonomy: human-required
Priority: high
Filed: 2026-12-09
Issued: 2026-12-09
Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/844
Epic: physiology-life
Consequence: judge
Lane: local-dev
Unattended: never
Witness: the failing test passes on Python 3.12 with the stub worker's sleep at 0.5 s, 1 s and 3 s (unpatched, 1 s and 3 s fail with the CI assertion), its file passes, and the full suite passes

## Request (human, 2026-12-09)

"Fix main test first", before shipping physiology-life p6c (PyAutoBrain#843), then
"Authorize, go" for the corrective-PR exception against Heart RED reason
`PyAutoBrain: Brain Tests failure on main`.

## Defect

`tests/test_physiology_attention_acts.py::test_live_check_faults_fire_one_row_and_one_draft_each_in_simulated_time`
fails on the Brain Tests Python 3.12 leg on push to main since b6299523d (#840) and
194e1eb2c (#842); a re-run of 48358820392 failed identically. `worker-blocked` never
fires.

Cause (diagnosed 2026-12-09 in a CI replica): the test's 24 ticks are simulated minutes,
but free task t1's stub worker (`FakeSpawner`, `_orchestrator.py`) is a real process that
sleeps 0.5 s of wall time, and t1 counts as done only once that process exits. On a fast
runner t1 is reaped too late for `worker-blocked`'s 5-minute set point to fall inside the
24 ticks. The failing legs were the fastest runs (172 s, 174 s; every passing leg
188-267 s). The race has existed since #838; 6a/6b only coincided with faster runners.

## Fix (test only)

In the test's `ScriptedLive`, override `spawn` to `os.waitpid` a real stub's pid, so t1
always ends before the next simulated minute. t2/t3 are unaffected (their spawner returns
pid 0). No library code changes.
