# Remodelling — Rank corrections and judgement before coordinated edits

Type: feature
Target: pyautobrain
Repos:
- PyAutoBrain
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Filed: 2026-12-23
Consequence: judge
Witness: On a historical case not used in phase 3, the new order is fixed before the replay and its ranking is reported beside the old one.
Review-minutes: 8
Unattended: never
Lane: any
Epic: remodelling

Follow-up to [phase 3](https://github.com/PyAutoLabs/PyAutoBrain/pull/945). Read the [epic ledger](https://github.com/PyAutoLabs/PyAutoMind/blob/main/draft/feature/pyautobrain/remodelling_source_code_refactoring_review.md) first. Held until the human approves the change and picks the case.

`merit` in PyAutoBrain agents/physiology/_remodelling_judgement.py compares corrections, coordinated edits, confidence, impact, then lower risk. In the blind Emcee and Zeus replay, a low-impact Beta and Gamma constructor tidy-up would have outranked the known scientific fault if its caller could have been verified, because it had one more coordinated edit.

Proposed order: corrections, confidence, impact, lower risk, then coordinated edits. Update the tests and docs/concepts/remodelling.md.

Do not judge the change on the Emcee and Zeus case, which suggested it. Offer the human two or three other cases with a known maintenance cost. Commit the order before the replay, use a fresh reviewer with history that stops before the fix, and report the result even if the old order does better.
