Three tests that failed when the clock ticked over mid-run now hold it still. Merged on the human's "Merge when green", 2026-12-22, CI 3/3 green.

- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/921
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/920

## What shipped
- `tests/_helpers.py` `hold_clock(monkeypatch)`: stops the clock for every loaded conductor and board module (they read it through `_dt`). Use it in any test that composes the same output twice and compares it.

## Verification
- With a clock that moves a minute on every read, 14 of 16 cases failed before and all 16 pass after. Full suite: 4666 passed, 2 skipped.

## Original prompt

# Hold the clock still in three tests that fail when it ticks

Type: bug
Target: pyautobrain
Repos:
- PyAutoBrain
Autonomy: supervised
Consequence: judge
Unattended: never
Priority: normal
Difficulty: small
Witness: With a clock that ticks on every read, the three tests fail before the change and pass after it.

Issue https://github.com/PyAutoLabs/PyAutoBrain/issues/920.

Three tests compose the same output twice and compare it. Each run stamps the time by itself, so they fail when a minute (or second) ticks over in between, turning CI on main red and blocking ships until a rerun.

- `test_cortex_conductor.py::test_the_cards_are_unchanged_without_a_results_site`
- `test_adaptation_verdict_review_fixes.py::test_the_two_process_write_path_and_printed_lines_match_main`
- `test_batch_process_brief_adaptation_only.py::test_other_shapes_compose_byte_identically_to_main`

- [ ] Hold the clock still for each comparison
- [ ] Prove it with a clock that ticks on every read: failing before, passing after

Tests only. Approved by the human in chat, 2026-12-22.
