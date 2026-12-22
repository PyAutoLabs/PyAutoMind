# Publish a Pulse digest and an Insight digest

Type: feature
Target: pyautobrain
Repos:
- PyAutoBrain
Autonomy: supervised
Consequence: judge
Unattended: never
Difficulty: medium
Epic: adaptation-pulse-insight
Phase: 12
Witness: one shift gives separate digests with a single review for the human; partial, late and empty runs each read correctly

Phase 12 of [Adaptation](adaptation_pulse_insight_epic.md). Read "Plan (2026-12-22)" there first. The human merges.

Follow the `### Homeostasis digest` pattern in `agents/conductors/batch/_digest.py`, grouping steps by the `organ` already kept in the counters. That pattern has not yet appeared in a live shift, so check it has worked first.

- Each digest leads with what was learned and why it matters, then experiments, outcomes, costs, decisions, blocked work, evidence and next experiments.
- Give a reason when a programme ran nothing: the 2026-12-21-pm shift did not.
- Late results amend the digest, or its totals say "at close".
- Link the full Auto digest. Give a short combined summary when both ran.
- Archive by shift and programme. Add no second review.

**Order:** after phase 1, PyAutoBrain#918 and Heart recovery phase 5, which edits the digest.
