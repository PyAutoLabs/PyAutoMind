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
