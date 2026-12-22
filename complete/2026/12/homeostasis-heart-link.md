Heart's dashboard links to the Homeostasis page. Phase 11, the last phase of the Homeostasis dashboard epic. Merged on the human's "Merge both", 2026-12-22, CI 2/2 green.

- library-pr: https://github.com/PyAutoLabs/PyAutoHeart/pull/416
- issue: https://github.com/PyAutoLabs/PyAutoHeart/issues/415

## What shipped
- One line above "Observed checks" in `heart/dashboard.py`, HTML only. The verdict, score, monitoring and the JSON, markdown and terminal outputs do not change.
- It sits above the section because the shared theme's `section_layout` folds every section shut: inside it, the link was invisible.

## Verification
- Full suite: 1796 passed. Visible without opening anything at 1280 and 390 px.

## Original prompt

# Link Heart to maintenance outcomes

Type: feature
Target: pyautoheart
Repos:
- PyAutoHeart
Autonomy: supervised
Consequence: judge
Unattended: never
Priority: high
Difficulty: medium
Witness: Renderer link test passes and readiness output is unchanged.

Homeostasis P11. Read draft/feature/pyautobrain/homeostasis_effectiveness_epic.md for dependencies and requirements before starting. Await epic approval and claim clearance.

Plan approved by the human in chat 2026-12-22, issue https://github.com/PyAutoLabs/PyAutoHeart/issues/415.

After P3 add a contextual link from heart/dashboard.py to Homeostasis. Preserve authoritative readiness and monitoring.

Preserve existing review gates, attribution boundaries and historical compatibility. No other orchestrator dashboard.
