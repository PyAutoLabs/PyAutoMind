# Give the longest-waiting kind of problem the next turn

Type: feature
Target: pyautobrain
Repos:
- PyAutoBrain
Autonomy: supervised
Consequence: judge
Unattended: never
Priority: high
Difficulty: medium
Witness: Replayed shifts name the longest-waiting kinds after any urgent breakage; caps and tiers unchanged; one setting restores the old order.

Plan approved by the human in chat 2026-12-22, issue https://github.com/PyAutoLabs/PyAutoBrain/issues/915.

Shifts always try sources in the same order, so some kinds of problem never get a turn. Phase 9 (#909) recorded a fairer order without using it. The human ruled on 2026-12-22 that shifts should use it.

- [ ] Review-needed maintenance tasks: the kind that has waited longest goes first, one task per kind before any kind gets a second, when filing and when picking
- [ ] The first slot stays reserved for an urgent new breakage, if there is one
- [ ] The record shows what the old order would have picked
- [ ] One setting restores the old order
- [ ] Replay the recorded shifts

Limits, tiers, permissions and human review do not change.
