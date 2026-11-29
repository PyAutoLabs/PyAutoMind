# Maintenance M7: CLI noise as a finding (plan first)

Type: feature
Target: pyautoheart
Repos:
- PyAutoHeart
Difficulty: large
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-11-29
Epic: autonomous-orchestrators
Phase: 14
Consequence: judge
Witness: a written plan for CLI-noise findings, approved by the human; its build slices are then filed as their own drafts
Review-minutes: 20
Lane: local-dev
Unattended: needs-slicing
Blocked-by: draft/feature/pyautoheart/maintenance_m3a_absolute_timing_budgets.md (M3a first)

Slice M7 of the maintenance scope review (phase 14). The plan is `Science/scratch/maintenance_scope_review_2026-11-29/PLAN.md`, approved by the human 2026-11-29 and copied into PyAutoBrain#769. Read its sections 1 (row 7), 3 and 7. Start after M3a.

**Plan only.** This slice writes a plan. Its build slices are filed after the human approves that plan.

## What

Plan how CLI noise (warnings, stray prints, library noise in tests and workspace scripts) becomes a keyed finding the maintenance orchestrator can file.

## Why

- The hygiene `noise` mode has no structured output and no key, so it is dropped (`_maintain.py:459`).
- It needs test and script runs to observe the noise. That is a Heart leg plus library workflows, not a Brain scan.

## Build (the plan must cover)

- A warnings capture in the unit and smoke CI runs (Heart leg plus library workflows).
- Key: `noise:<repo>:<warncls>:<module>:<msg>`, normalised across stack versions so the same warning keeps the same key.
- Where the record is published and how Brain reads it.
- Tier floor `judge`.
- The slices that build it, each with a `Witness:` and a tier.

## Witness

A written plan, approved by the human. Then its own slices are filed.

## Not in this slice

- Any build. Any fix to a noisy module.

## Human decisions that apply (all approved 2026-11-29)

5. Tier floors: `noise` findings are `judge`.
