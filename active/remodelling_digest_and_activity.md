# Remodelling — Report reviews in the shift digest and activity feed

Type: feature
Target: pyautobrain
Repos:
- PyAutoBrain
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Filed: 2026-12-22
Consequence: judge
Witness: Single and mixed shift replays reconcile digest and activity counts with no cross-process attribution.
Review-minutes: 14
Unattended: never
Lane: any
Epic: remodelling
Phase: 7
Issued: 2026-12-24
Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/952

Read the [epic ledger](https://github.com/PyAutoLabs/PyAutoMind/blob/main/draft/feature/pyautobrain/remodelling_source_code_refactoring_review.md) in Mind and apply its scientific safeguards. The human approved this phase.

Extend batch _digest.py and its validation. Render a versioned activity.json from the same attributed records, borrowing board/_homeostasis_activity.py conventions. Show decisions, reviewed scope, preserved code, blocked evidence, cost and next action. Test empty, stale, interrupted, duplicated and mixed shifts, escaping and private-path removal. Evaluate gate C with the replay evidence.
