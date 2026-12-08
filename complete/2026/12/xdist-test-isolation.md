## xdist-test-isolation
- issue: https://github.com/PyAutoLabs/PyAutoFit/issues/1833
- completed: 2026-12-08
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1834
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1834

- Cause: the autouse `do_remove_output` in `test_autofit/conftest.py` emptied the shared `test_autofit/output` after each test, so under `pytest -n 4` one worker deleted another worker's fit mid-write. That hit about a dozen files, not only test_gradient_mode and test_atomic_write.
- Fix: each xdist worker writes to `test_autofit/output/xdist_<worker>` (git-ignored, removed at session end); serial runs are unchanged. No library code changed.
- Result: full suite `-n 4` (twice) and serial: 4446 passed, 2 skipped, 1 xfailed, 0 failed (was 20 failed + 3 errors under `-n 4`).

## Original prompt

# test_gradient_mode and test_atomic_write fail when PyAutoFit tests run in parallel

Type: bug
Target: PyAutoFit
Repos:
- PyAutoFit
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: glance
Issued: 2026-12-08
Issue: https://github.com/PyAutoLabs/PyAutoFit/issues/1833
Witness: `python -m pytest test_autofit -n 4` on main passes `test_autofit/non_linear/test_gradient_mode.py` and `test_autofit/tools/test_atomic_write.py`, three runs in a row

Request (human, 2026-12-08, after PyAutoHands#350): sort the follow-up "PyAutoFit's `test_gradient_mode` and `test_atomic_write` fail on `main` when the tests run in parallel."

## Situation

- Seen 2026-12-08 on the laptop (venv PyAuto313). `pytest test_autofit -q -n 4` gave 20 failed + 3 errors, all in these two files, for example:
  - `test_gradient_mode.py::test__multi_start_forward_and_reverse_give_the_same_fit[scaler]` / `[bijector]`
  - `test_gradient_mode.py::test__multi_start_resolves_the_analysis_declaration_when_unset`
  - `test_gradient_mode.py::test__multi_start_keyword_overrides_the_analysis_declaration`
  - `test_atomic_write.py::TestCorruptOutputDoesNotPoisonTheNextRun::test__truncated_summary_lets_the_next_run_proceed`
- The same two files on canonical `main` with `-n 4`: 4 failed, 33 passed. Run serially: 37 passed. So the failures depend on parallel runs, probably shared output paths or shared global state between xdist workers.
- PR CI runs the suite without `-n`, so it stays green. Shift workers use `-n 4` (ruling S1), so they see false failures.

## Goal

Find the shared state (likely a fixed output path or a module-level config/mode toggle) and isolate it per test, for example with `tmp_path` or a fixture that restores state. Do not mark the tests serial-only unless isolation is impossible.
