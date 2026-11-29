# Maintenance M7a: capture warnings in the library unit runs

Type: feature
Target: pyautoheart
Repos:
- PyAutoHeart
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-11-29
Issued: 2026-11-29
Epic: autonomous-orchestrators
Phase: 14
Consequence: judge
Witness: a lib-tests run on a library PR head uploads `cli_noise.json` (schema `cli_noise/1`) in `unit-timings-<py>` with at least one known warning row; the unit wall-clock is within Heart's baseline (CI vs baseline, `Before → after:` in the PR body); the plugin's and normaliser's tests fail on base
Review-minutes: 15
Lane: local-dev
Unattended: ready

Build slice M7a of the CLI-noise plan, PyAutoHeart#380 (approved by the human 2026-11-29). Read the plan in that issue first: "Key and normalisation" and "Slice M7a".

## What

- `heart/cli_noise.py`: the normaliser and key, `noise:<repo>:<warncls>:<module>:<msg>`. Not `heart/noise.py`, which is the git-porcelain classifier. Golden tests: the same warning from two stack versions gives one key.
- `heart/pytest_cli_noise.py`, a pytest plugin: `pytest_warning_recorded` collects warnings, `report.caplog` collects WARNING-or-above records from `auto*` loggers, and `pytest_sessionfinish` writes `test-results/cli_noise.json`. It never fails a test; on error it writes `{"error": …}`.
- `.github/workflows/lib-tests.yml` `unittest` job: Heart's checkout goes on `PYTHONPATH` and `-p heart.pytest_cli_noise` is added to the pytest line. Same artifact, same `if: always()`.

## Not in this slice

- Smoke capture (M7b), aggregation and board (M7c), the Brain source (M7d).
- Stray prints from passing tests (human choice 2, 2026-11-29: out).
