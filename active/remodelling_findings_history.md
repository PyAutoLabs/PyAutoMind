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
Issued: 2026-12-23
Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/946

Read the [epic ledger](https://github.com/PyAutoLabs/PyAutoMind/blob/main/draft/feature/pyautobrain/remodelling_source_code_refactoring_review.md) in Mind and apply its scientific safeguards. The human approved phases 4, 5 and 6 on 2026-12-23 (chat: "Do 4 5 6 auto mode").

Define a versioned finding record with stable identity, revision evidence, decisions, provenance and reconsideration conditions. Follow agents/physiology/_experiments.py for replay and unknown values. Keep decision history in Mind through existing lifecycle conventions. Test reruns, changed paths, collisions, stale evidence and unreadable records. Compare a second bounded sample with existing Mind and Homeostasis work for gate B.
