Merged PyAutoBrain#768 on 2026-11-29 (in-turn, on the human's "Merge when green").

A maintenance `brief --new` used to drop every finding outside its tiers without a line: `maintenance_lane` passed `only=in_tiers` to the writer, and the writer skips those keys silently. A `tiers: glance` brief therefore hid all census and timing (`judge`) work. Shift 2026-11-29-pm read 48 findings and accounted for only 6.

Now:
- `maintenance_lane` lists the out-of-tier findings under `### Out of tier (N)` with their reason.
- A preview lists each in-tier finding as skipped ("preview: would be offered to the writer").
- Filed + skipped + out of tier equals the header's "N finding(s) read".
- `_maintain_write` is unchanged, so the keep-Heart-green lane is unaffected.

Evidence:
- **Witness, live preview 2026-11-29:** 29 read = 0 filed + 4 skipped + 25 out of tier (20 census, 5 timing).
- **Tests:** the new parametrized test covers written, preview and cap-reached runs; a control against the old code fails. Suite 2961 passed; CI 2/2 GREEN.
- **Review:** an independent Opus review found two gaps (the preview still hid in-tier findings; the test never checked the sum). Both were fixed, and the second round was CLEAN.
- **Heart:** dev-ship GREEN.

Follow-on: the Fable scope review (`draft/research/pyautobrain/fable_review_maintenance_orchestrator_scope.md`) decides how those 25 findings become shift work.

## Original prompt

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
