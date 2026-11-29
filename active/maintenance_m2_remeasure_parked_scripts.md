# Maintenance M2: parked scripts are re-measured

Type: feature
Target: pyautoheart
Repos:
- PyAutoHeart
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-11-29
Issued: 2026-11-29
Epic: autonomous-orchestrators
Phase: 14
Consequence: judge
Witness: a census row carries `cap_s`, `seconds`, `passed` and `measured_at`; a row that now passes comes out `glance` in `batch maintain --dry-run`
Review-minutes: 15
Lane: local-dev
Unattended: ready

Slice M2 of the maintenance scope review (phase 14). The plan is `Science/scratch/maintenance_scope_review_2026-11-29/PLAN.md`, approved by the human 2026-11-29 and copied into PyAutoBrain#769. Read its "short answer" (reason 2), sections 1 (row 4), 2 and 7. Build it after M3 (M3a and M3b): an ordering choice, not a hard dependency.

## What

A weekly Heart cloud leg runs each parked SLOW census row under its cap and publishes the result. That makes the census `glance` branch reachable, so un-parking a script that now passes can merge unattended.

## Why

- A census row is `glance` only with structured proof that it passes under its cap (`_maintain.py:219-232,702`). Heart publishes no such fields.
- A correctly parked SLOW row is over its cap by definition, so that branch is dead code today. All 20 census rows came out `judge` on 2026-11-29.
- The 11-27 decision "glance for census marker removals" cannot be reached without fresh measurements.

## Build

- A weekly cloud workflow leg in Heart. Never the laptop.
- It runs each SLOW row under its cap.
- The census publishes, per row: `cap_s`, `seconds`, `passed`, `measured_at`.
- Keep the cost to a few CI hours a week at most. Skip rows that are RAL-sized or hours-long.
- Brain's census `glance` branch reads these fields; adjust it if the field names need it.

## Witness

A census row carries the four fields. A row that now passes comes out `glance` in the dry run.

## Not in this slice

- Fixing or speeding up a parked script: that is `judge` work a shift does from the finding.
- NEEDS_FIX rows: they stay `judge`.

## Human decisions that apply (all approved 2026-11-29)

5. Tier floors: un-parking a SLOW row that now passes is `glance` (diff is `no_run.yaml` only, and the PR's own smoke run passes under the cap).
8. A weekly Heart cloud leg re-measures parked scripts, up to a few CI hours a week, after M3.
