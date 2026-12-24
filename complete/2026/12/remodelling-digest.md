# Remodelling digest and activity feed — phase 7

Merged PyAutoBrain#953 at e4f400e. Closes PyAutoBrain#952.
The shift digest lists each review's proposals, deferrals, code left alone, missing evidence, cost and next action. The Brain board publishes `remodelling/activity.json` (version 1) from the shift records and the findings ledger, and names any mismatch. All four checks passed. An independent review found faults, all fixed; the fixes were not reviewed again. Gate C evidence is in the ledger. No real shift has run a review yet.

## Original prompt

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
