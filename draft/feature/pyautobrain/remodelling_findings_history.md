# Remodelling — Remember findings and human decisions

Type: feature
Target: pyautobrain
Repos:
- PyAutoBrain
- PyAutoMind
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Filed: 2026-12-22
Consequence: judge
Witness: Replaying a finding creates no duplicate and new evidence can reopen a deferred decision without losing its history.
Review-minutes: 14
Unattended: never
Lane: any
Epic: remodelling
Phase: 4

Read the [epic ledger](https://github.com/PyAutoLabs/PyAutoMind/blob/main/draft/feature/pyautobrain/remodelling_source_code_refactoring_review.md) in Mind and apply its scientific safeguards. Held until phase 3 ships, gate A passes and the human approves this phase.

Define a versioned finding record with stable identity, revision evidence, decisions, provenance and reconsideration conditions. Follow agents/physiology/_experiments.py for replay and unknown values. Keep decision history in Mind through existing lifecycle conventions. Test reruns, changed paths, collisions, stale evidence and unreadable records. Compare a second bounded sample with existing Mind and Homeostasis work for gate B.
