Merged PyAutoHands#345 on 2026-11-30 (human `/prm`). This is build slice M7b of the CLI-noise plan (PyAutoHeart#380); its issue was PyAutoHands#344.

Smoke runs record CLI noise.
- **Parser:** the new `autohands/cli_noise.py` parses stderr warnings and `WARNING:<logger>:` lines, plus one strict anchored stdout logging format (`YYYY-MM-DD HH:MM:SS,mmm - <logger> - WARNING|ERROR|CRITICAL - <msg>`).
- **Capture:** `build_util.execute_script` parses the full streams on PASS and stores no tails.
- **Output:** `result_collector.py` writes `test-results/cli_noise.json` (`cli_noise/1`, with `error_by`), and `aggregate_results.py` skips that file.
- **Heart side:** M7c's reader already looks in the `smoke-timings-<py>` downloads.

Evidence:
- **Tests:** suite 639 passed. CI 3/3 green at `3a80c4d`; merged as `2169080`.
- **Firewall:** the first CI run failed the tenant firewall on real workspace and library names in a comment and a test path. That is fixed in `3a80c4d` and verified locally on a root with canonical folder names.
- **Review:** an independent Opus review found two issues, stdout log lines and the cap slice. Both are fixed; the single anchored stdout format was the auto-mode decision.

Still open:
- **Witness, live half:** a smoke run on `main` uploads `cli_noise.json`, and Heart's noise block lists smoke rows.

## Original prompt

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
Issued: 2026-11-30
Epic: autonomous-orchestrators
Phase: 14
Consequence: judge
Witness: a smoke run on a workspace PR uploads `test-results/cli_noise.json` (schema `cli_noise/1`) in `smoke-timings-<py>`; smoke wall-clock is within Heart's baseline; the stderr parser's tests fail on base
Review-minutes: 15
Lane: local-dev
Unattended: ready

Build slice M7b of the CLI-noise plan, PyAutoHeart#380 (approved by the human 2026-11-29). Read "Slice M7b" there first.

## What

- PyAutoHands `build_util.execute_script` keeps the last 200 lines of stderr on PASS too. Today a PASS drops all output.
- `result_collector` parses Python's `file:line: Category: message` warning lines and the default `WARNING:<logger>:…` logging lines into `warnings: [...]`.
- The runner writes `test-results/cli_noise.json` next to `smoke_timings.json`, so Heart's `smoke-tests.yml` upload carries it. Stdout is not scanned: tutorials print on purpose.

## Not in this slice

- Unit capture (M7a), aggregation and board (M7c), the Brain source (M7d).
