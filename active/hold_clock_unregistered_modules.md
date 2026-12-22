# Hold the clock in modules loaded unregistered

Type: bug
Target: pyautobrain
Repos:
- PyAutoBrain
Priority: high
Difficulty: small
Autonomy: supervised
Issued: 2026-12-22
Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/938

Human, in chat 2026-12-22: "Do this task here: 'Fix the clock hold for the Cortex test'".

`tests/test_cortex_conductor.py::test_the_cards_are_unchanged_without_a_results_site` fails at random. It builds the same page twice and compares, and fails when a second ticks over in between. Seen in CI on #937 (Python 3.13), which does not touch it, and once locally.

**Cause.** `hold_clock` (`tests/_helpers.py`, #920) holds the time only in modules listed in `sys.modules`. This test loads the Cortex conductor with `register=False`, so its clock keeps running.

**Plan.** Test code only.
1. `load_module` remembers the modules it loads unregistered, and `hold_clock` holds those too.
2. A test that a module loaded either way is held, which fails before the fix without relying on luck.
3. Check the other tests that build output twice for the same gap.

The comparison stays exact and the pages keep their timestamps.
