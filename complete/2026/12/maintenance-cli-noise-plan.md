- issue: https://github.com/PyAutoLabs/PyAutoHeart/issues/380
- completed: 2026-12-02
- summary: Plan only (research, no code). The CLI-noise plan was approved by the human on 2026-11-29 and split into build slices M7a–M7d. All four were built and merged on 2026-11-30 and have their own completion records: maintenance-unit-warnings-capture (M7a), maintenance-smoke-warnings-capture (M7b, PyAutoHands#345), maintenance-noise-board-block (M7c, PyAutoHeart#390) and maintenance-noise-source (M7d, PyAutoBrain#786).
- closure: Heart#380 was closed on 2026-11-30 by the heart-health workflow's auto-closer, not by the human. Its search `"[heart-health]"` also matches issue bodies, and this plan's body mentions `heart-health.yml`. That mis-close made Mind's Registry Reconcile red (closed issue still listed as pending). The human chose to close the plan out here rather than reopen the issue on 2026-12-02, in the /health review. The auto-closer bug is filed as draft/bug/pyautoheart/heart_health_autoclose_matches_issue_bodies.md.

## Original prompt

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
Issued: 2026-11-29
Epic: autonomous-orchestrators
Phase: 14
Consequence: judge
Witness: a written plan for CLI-noise findings, approved by the human; its build slices are then filed as their own drafts
Review-minutes: 20
Lane: local-dev
Unattended: needs-slicing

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
