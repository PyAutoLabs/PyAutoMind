A maintenance shift no longer restarts work finished after its scan, and shows which kinds of problem never get a turn. Second and last PR for Phase 9 of the Homeostasis dashboard epic. Merged on the human's "Merge when green", 2026-12-22, CI 3/3 green.

- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/911
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/909

## What shipped
- `_closings.recently_closed`: a problem whose `complete/` record was added (git time) after the reading that lists it is neither filed nor named until a newer reading. At most 24 h for a failing workflow, 7 days for the rest. Outside git or in a shallow clone it holds nothing.
- `_turns.py`: the record's `### Waiting for a turn`, `### Shadow order (N, not used)` and `### Prevention candidates`; "Who gets a turn?" and "Worth one lasting fix?" on the Homeostasis page. Caps, tiers and the real order are unchanged, and nothing is filed.

## Verification
- Full suite: 4628 passed, 2 skipped. Independent review in two passes; the second confirmed the fixes and asked for one wording change, made and tested but not reviewed again.
- Seven shifts from 30 November to 21 December replayed against the Mind of the day: the fix restarted on 18 December is held, with two slow tests closed that day; nothing is held in the other five.
- In those shifts warnings in tests were passed over seven times and old version limits six, with no turn for either.

## Follow-ups (none filed)
- Human decision, after a few shifts have recorded it: whether shifts should use the fairer order.
- A third clock-tick test: `test_cortex_conductor.py::test_the_cards_are_unchanged_without_a_results_site` (failed on main after PyAutoBrain#910, passed on rerun). The other two are named in `maintenance-causes.md`.
- Next: Phase 10, the capacity evaluation.

## Original prompt

# Reconcile stale candidates and surface starvation

Type: feature
Target: pyautobrain
Repos:
- PyAutoBrain
Autonomy: supervised
Consequence: judge
Unattended: never
Priority: high
Difficulty: medium
Witness: Replay six briefs with known Growth work and recurring warnings. No obsolete dispatch, hidden recurrence or silent change to permissions or caps.

Homeostasis P9. Read draft/feature/pyautobrain/homeostasis_effectiveness_epic.md for dependencies and requirements before starting. Await epic approval and claim clearance.

After the existing maintenance_writer_known_cause_link_and_noise_grouping.md work, reuse grouped keys and reconcile recent completions before dispatch. Report ageing categories and prevention candidates. Shadow proposed ranking changes.

Plan approved by the human in chat 2026-12-21, issue https://github.com/PyAutoLabs/PyAutoBrain/issues/909. It starts after https://github.com/PyAutoLabs/PyAutoBrain/issues/908 merges.

Preserve existing review gates, attribution boundaries and historical compatibility. No other orchestrator dashboard.
