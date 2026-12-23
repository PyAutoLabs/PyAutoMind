# Remodelling discovery — phase 2

Merged PyAutoBrain#941 at b114fe4 on 2026-12-23. Closes PyAutoBrain#936.
A read-only scan of a bounded local Git range reports repeated joint edits as leads, with skipped files and inspection limits. The documented replays gave 19 leads for the Sibson range and none for the line-ending change. All four checks passed. 11 of the 19 leads involve test files and no refactor has been justified yet. The human approved phase 3 on 2026-12-23, including a test-file filter and a second historical case.

## Original prompt

# Remodelling — Find recurring maintenance costs independently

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
Witness: A bounded replay surfaces a repeated multi-file fix and discounts a mass formatting change.
Review-minutes: 14
Unattended: never
Lane: any
Epic: remodelling
Phase: 2
Issued: 2026-12-22
Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/936

Read the [epic ledger](https://github.com/PyAutoLabs/PyAutoMind/blob/main/draft/feature/pyautobrain/remodelling_source_code_refactoring_review.md) in Mind and apply its scientific safeguards. Gate A and phase 2 approved by the human on 2026-12-22. Phase 1 shipped. The human approved coordination with #932 for phase 2.

Extend the pilot collector with a repository, revision range and inspection budget. Use changed symbols, import direction, repeated joint edits and structural similarity to select review areas without a pre-filed task. Include growing special cases, pass-through wrappers and competing configuration paths. Report skipped files, shallow history and exhausted budgets. Test renames, generated files, broad churn and a quiet interval. Produce leads only.
