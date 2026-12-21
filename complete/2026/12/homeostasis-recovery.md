The Homeostasis page says whether each merged maintenance fix worked, from readings taken after it merged. Phase 7 of the Homeostasis dashboard epic. Merged on the human's "Merge when green", 2026-12-21, CI 3/3 green.

- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/905
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/903

## What shipped
- `board/_homeostasis_recovery.py` joins closed tasks that carry a finding's key to their pull requests and the Homeostasis history: waiting, confirmed, still reported afterwards, came back, or cannot be judged. One problem counts once; credit follows the shift records.
- Merges and runs are kept as `evidence` on the history's daily line. New `homeostasis/fixes.html` and `fixes.json`. Five metrics are now measured.

## Verification
- First real publish (run 50918109263): 30 fixes, 4 confirmed, 3 still reported, 1 waiting, 22 cannot be judged; 37 merges and 6 runs kept.
- Full suite 4530 passed at 49c03a7; independent review in three passes, every must-fix fixed.

## Limits and follow-ups (none filed)
- A skipped script absent from the smoke list, a release finding, and a fix made in another repository can never be confirmed: no per-script or per-version run evidence exists.
- Slow after their fix: PyAutoLens `test_analysis_point_gradient_mode.py` and `test_fit_caching.py`, PyAutoFit `test_conformance_backend.py`.
- `tests/test_adaptation_verdict_review_fixes.py::test_the_two_process_write_path_and_printed_lines_match_main` can fail when the minute changes between its two runs.
- Next: P8, the graphs and trends.

## Original prompt

# Verify recovery against fresh evidence

Type: feature
Target: pyautobrain
Repos:
- PyAutoBrain
Autonomy: supervised
Consequence: judge
Unattended: never
Priority: high
Difficulty: medium
Witness: Merged with stale evidence remains pending. Test fresh pass, unrelated pass, recurrence, duplicate, false positive, shared cause and no double credit.

Homeostasis P7. Read draft/feature/pyautobrain/homeostasis_effectiveness_epic.md for dependencies and requirements before starting. Await epic approval and claim clearance.

Implement parent Phase 5 transitions per cause and episode. Match a later authoritative witness to the original failure and fix revision. Separate external, Growth, no-code and Homeostasis outcomes.

Preserve existing review gates, attribution boundaries and historical compatibility. No other orchestrator dashboard.
