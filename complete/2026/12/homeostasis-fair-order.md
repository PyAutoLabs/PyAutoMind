Maintenance tasks that need review now go to the kind that has waited most shifts, one task per kind before any kind gets a second. Merged on the human's "Merge 918", 2026-12-22, before the six-task trial shift: the trial now follows the `heart-recovery` early release, so it no longer tests this change alone.

- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/918
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/915

## What shipped
- Fair order for `judge` maintenance drafts, when filed and when picked. The first slot stays reserved for an urgent new breakage.
- Each shift record shows about what the old order would have named, and the Homeostasis page says which order is in use.
- `config/maintenance_order.yaml` `judge: fixed` restores the old order; it is also the fallback when shift records cannot be read.
- Caps, tiers, permissions, the `glance` order and human review are unchanged.

## Verification
- CI green (3 of 3) on the PR head. Merged onto main with PyAutoBrain#927, 1,527 batch, maintenance, Homeostasis and incident tests passed before the merge.
- Independent review in two passes, ending clean (see the PR).

## For the trial shift
- It will change two things at once: this order and, if phase 5 has merged, Recovery. To separate them, set `judge: fixed`.

## Original prompt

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
