# Give Homeostasis its own shift digest in Auto

Merged [PyAutoBrain #890](https://github.com/PyAutoLabs/PyAutoBrain/pull/890) at a2d249f on 2026-12-21, closing [#889](https://github.com/PyAutoLabs/PyAutoBrain/issues/889).

Auto and maintenance-only shifts now include a Homeostasis digest. It lists the maintenance tasks, what workers reported, why work waited, costs and the shared review rows that need attention. The review table and merge order stay shared. The `For /prm` evidence block no longer picks up Growth PRs. Written in Codex, then reviewed and shipped from Claude. The Python 3.12 suite passed with 4,301 tests and 3 skips, and both CI jobs passed. The 18 and 21 December shifts were replayed on copies.

Known limitation: links between sections work in the Markdown record but not in the GitHub issue comment, which has no heading anchors.

## Original prompt

# Separate maintenance evidence in Auto

Type: feature
Target: pyautobrain
Repos:
- PyAutoBrain
Autonomy: supervised
Consequence: judge
Unattended: never
Priority: high
Difficulty: medium
Witness: Replay 18 and 21 PM, standalone and missing-proof records. No Growth costs or duplicate review actions. Legacy validation passes.

Homeostasis P2. Read draft/feature/pyautobrain/homeostasis_effectiveness_epic.md for dependencies and requirements before starting. Await epic approval and claim clearance.

Extend _digest.process_lines and validation using process picks, skipped candidates, proofs, costs and dependencies. Cover all epic Phase 2 outcomes. Give standalone and joint runs stable process anchors, link Auto secondarily, preserve the shared review table and merge order.

Preserve existing review gates, attribution boundaries and historical compatibility. No other orchestrator dashboard.
