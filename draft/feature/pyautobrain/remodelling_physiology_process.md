# Remodelling — Register the Remodelling review process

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
Witness: The generated registry and process contract agree and no development executor or merge authority is granted.
Review-minutes: 14
Unattended: never
Lane: any
Epic: remodelling
Phase: 5

Read the [epic ledger](https://github.com/PyAutoLabs/PyAutoMind/blob/main/draft/feature/pyautobrain/remodelling_source_code_refactoring_review.md) in Mind and apply its scientific safeguards. Held until phase 4 ships, gate B passes and the human approves this phase.

Use config/physiology.yaml, bin/physiology_sync.py and agents/physiology/process_remodelling.py. Reuse _contract.py and extend executor validation only as needed for read-only review. Specify sources, brief admission, digest line and empty merge tiers. Review fixed process lists and generated consumers. Test registry round trip, forbidden actions and unchanged existing briefs. Leave live dispatch disabled.
