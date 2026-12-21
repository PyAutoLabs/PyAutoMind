# Persist comparable maintenance observations

Type: feature
Target: pyautobrain
Repos:
- PyAutoBrain
Autonomy: supervised
Consequence: judge
Unattended: never
Priority: high
Difficulty: medium
Witness: Replay same-day and older data, corrupt input and failed fetch. No shrinking history, invented zeros or comparisons across coverage breaks. Rebuild results from cited observations.

Homeostasis P6. Read draft/feature/pyautobrain/homeostasis_effectiveness_epic.md for dependencies and requirements before starting. Await epic approval and claim clearance.

Specify schema, metric dictionary and provenance per parent Phase 4. Persist sanitized versioned daily observations using board/_hygiene_ledger.py safeguards and durable revisioned source records. Separate raw keys, cause mapping versions and coverage epochs.

Preserve existing review gates, attribution boundaries and historical compatibility. No other orchestrator dashboard.
