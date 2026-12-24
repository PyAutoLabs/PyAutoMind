# Remodelling review process — phase 5

Merged PyAutoBrain#949 at d6ed888. Closes PyAutoBrain#948.
Registers Remodelling (architecture orchestrator) with a read-only `review` executor. The registry refuses a merge tier for it, whatever its status. Status `building`, so no brief can name it until phase 6. All four checks passed, after one re-run the human approved because GitHub's runner shut down.

## Original prompt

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
Issued: 2026-12-24
Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/948

Read the [epic ledger](https://github.com/PyAutoLabs/PyAutoMind/blob/main/draft/feature/pyautobrain/remodelling_source_code_refactoring_review.md) in Mind and apply its scientific safeguards. The human approved phases 4, 5 and 6 on 2026-12-23 (chat: "Do 4 5 6 auto mode").

Use config/physiology.yaml, bin/physiology_sync.py and agents/physiology/process_remodelling.py. Reuse _contract.py and extend executor validation only as needed for read-only review. Specify sources, brief admission, digest line and empty merge tiers. Review fixed process lists and generated consumers. Test registry round trip, forbidden actions and unchanged existing briefs. Leave live dispatch disabled.
