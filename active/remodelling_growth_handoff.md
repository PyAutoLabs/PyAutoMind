# Remodelling — Route explicitly approved findings to Growth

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
Witness: One approved finding yields one traceable Mind refactor prompt and replaying approval creates no duplicate.
Review-minutes: 14
Unattended: never
Lane: any
Epic: remodelling
Phase: 8
Issued: 2026-12-24
Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/954

Read the [epic ledger](https://github.com/PyAutoLabs/PyAutoMind/blob/main/draft/feature/pyautobrain/remodelling_source_code_refactoring_review.md) in Mind and apply its scientific safeguards. The human approved this phase.

Use Mind intake and the existing Refactor and Growth workflow. Carry finding identity, approval, base revision, callers, invariants, independent review and verification requirements into the prompt. Link subsequent issue, PR and outcome. Refuse stale, withdrawn, unapproved or already-filed proposals. Test offline with simulated lifecycle transitions. Preserve normal claims, plan review and human merge. No direct conductor calls or authority to enqueue from discovery.
