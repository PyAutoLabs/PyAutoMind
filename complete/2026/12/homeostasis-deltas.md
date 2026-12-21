# Recover Homeostasis shift comparisons across checkouts

Merged [PyAutoBrain #886](https://github.com/PyAutoLabs/PyAutoBrain/pull/886) at f705fea on 2026-12-21, closing [#885](https://github.com/PyAutoLabs/PyAutoBrain/issues/885).

The maintenance retry now resolves a shift record inside the current batch directory and checks its heading. It saves the dated after observation, distinguishes evidence from a later brief and fills pending CI minutes without replacing findings. The December records were replayed on copies only. The Python 3.12 suite passed with 4,292 tests and 3 skips. Both CI jobs passed.

## Original prompt

# Recover shift comparisons across clones

Type: feature
Target: pyautobrain
Repos:
- PyAutoBrain
Autonomy: supervised
Consequence: judge
Unattended: never
Priority: high
Difficulty: medium
Witness: Move a fixture between clones, close twice and retry next day. One section survives and only pending CI changes. Missing and partial inputs stay unknown.

Homeostasis P1. Read draft/feature/pyautobrain/homeostasis_effectiveness_epic.md for dependencies and requirements before starting. Await epic approval and claim clearance.

In _batch.deltas_backstop and _board_delta use validated slot-local Mind records, retain legacy reads and reject mismatches or paths outside the batch root. Persist comparable after evidence and timestamp at late close. Surface missing snapshots and pending CI.

Preserve existing review gates, attribution boundaries and historical compatibility. No other orchestrator dashboard.
