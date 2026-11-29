# Maintenance brief silently drops findings outside its tiers

Type: bug
Target: PyAutoBrain
Repos:
- PyAutoBrain
Difficulty: small
Autonomy: supervised
Priority: high
Status: draft
Filed: 2026-11-29
Epic: autonomous-orchestrators
Phase: 14
Consequence: glance
Witness: a maintenance `brief --new` run on a fixture board holding `judge`-floor census and timing findings, under `--maintenance-tiers glance`, lists every one of them in the brief's `## Maintenance` section with the reason "tier judge not in the brief's tiers (glance)". The section's counts add up: filed + skipped + out-of-tier = findings read.
Review-minutes: 5
Lane: local-dev
Unattended: ready
Issued: 2026-11-29
Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/767

## What happened

Shift `batches/2026-11-29-pm.md` (PyAutoMind#614) read 48 findings, but its `## Maintenance` section accounts for only 6 of them (4 filed, 2 skipped). A live read the same day shows why the rest vanished:

| Source | Tier floor | Count |
|---|---|---|
| census | judge | 20 |
| timing | judge | 5 |
| hygiene:escapes | glance | 2 |
| monitoring | glance | 2 |

`maintenance_lane` (`agents/conductors/batch/_batch.py`) builds `in_tiers = {f.key for f in found if f.tier_floor in tiers}` and passes `only=in_tiers` to `_maintain_write.file_findings`. The writer's loop does `continue` on a key outside `only` without recording a skip. So every `judge`-floor finding, which includes all census and timing speed-up work, disappears from the brief with no line saying so.

A shift must never hide work it passed over. The human read this brief as "the boards have almost nothing to do".

## Fix

- In `file_findings`, record each key that `only` excludes as a skip with its reason. Alternatively, have `maintenance_lane` list them under a new `### Out of tier (N)` subsection of `maintenance_section`.
- Make the section's counts add up: read = filed + skipped + out of tier, with no gap.
- A test on a fixture board with `judge` census and timing findings under `--maintenance-tiers glance`.
