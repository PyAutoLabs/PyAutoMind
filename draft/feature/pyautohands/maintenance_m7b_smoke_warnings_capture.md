# Maintenance M7b: capture warnings in the workspace smoke runs

Type: feature
Target: pyautohands
Repos:
- PyAutoHands
- PyAutoHeart
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-11-29
Epic: autonomous-orchestrators
Phase: 14
Consequence: judge
Witness: a smoke run on a workspace PR uploads `test-results/cli_noise.json` (schema `cli_noise/1`) in `smoke-timings-<py>`; smoke wall-clock is within Heart's baseline; the stderr parser's tests fail on base
Review-minutes: 15
Lane: local-dev
Unattended: ready
Blocked-by: draft/feature/pyautoheart/maintenance_m7a_unit_warnings_capture.md (the `cli_noise/1` schema and normaliser)

Build slice M7b of the CLI-noise plan, PyAutoHeart#380 (approved by the human 2026-11-29). Read "Slice M7b" there first.

## What

- PyAutoHands `build_util.execute_script` keeps the last 200 lines of stderr on PASS too. Today a PASS drops all output.
- `result_collector` parses Python's `file:line: Category: message` warning lines and the default `WARNING:<logger>:…` logging lines into `warnings: [...]`.
- The runner writes `test-results/cli_noise.json` next to `smoke_timings.json`, so Heart's `smoke-tests.yml` upload carries it. Stdout is not scanned: tutorials print on purpose.

## Not in this slice

- Unit capture (M7a), aggregation and board (M7c), the Brain source (M7d).
