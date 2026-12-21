# Keep a comparable daily history of maintenance findings

Merged [PyAutoBrain #902](https://github.com/PyAutoLabs/PyAutoBrain/pull/902) at 2105a450 on 2026-12-21, closing [#900](https://github.com/PyAutoLabs/PyAutoBrain/issues/900). The plan was approved in chat; CI was green and the independent review ended CLEAN.

`board/_homeostasis_history.py` publishes `homeostasis_history.jsonl`: one line per UTC day of every raw finding key per source, with what that read covered. Days compare only on equal coverage, unknown is never zero or fixed, past days never change, and results rebuild from the observations they cite. `config/homeostasis_metrics.yaml` defines each metric.

For the next phases:

- The first publish seeded 21 days, 27 November to 21 December, without 1, 9, 14 and 15 December. Only hygiene days from 2 December (`artifacts` from 19 December) compare; every other source starts at 21 December.
- Noise is a minimum: 11 of its 16 repositories had more messages than Heart shows.
- "No longer reported" is not a verified fix. P7 owns that. A key the board still has an unsettled row for is `carried`.
- Bump a source's number in `RULES` when its keys, its filing rules or a hygiene scanner's rules change.
- The history has one copy, on the published site. About 33 KB a day.

## Original prompt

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
