# Maintenance M8: filing housekeeping

Type: feature
Target: pyautobrain
Repos:
- PyAutoBrain
Difficulty: small
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-11-29
Epic: autonomous-orchestrators
Phase: 14
Consequence: judge
Witness: the 3 stale `maint_*` drafts are closed with a reason; a deleted prompt's key is re-filed on the next run; the new tests fail on base
Review-minutes: 15
Lane: local-dev
Unattended: ready
Blocked-by: draft/feature/pyautobrain/maintenance_m1_judge_tasks_may_start.md (M1 first)

Slice M8 of the maintenance scope review (phase 14). The plan is `Science/scratch/maintenance_scope_review_2026-11-29/PLAN.md`, approved by the human 2026-11-29 and copied into PyAutoBrain#769. Read its sections 1 (rows 10 and 13), 5 and 7. Build after M1.

## What

Keep the filing state honest so a defect is never hidden for good and a cleared defect does not leave a draft behind.

## Why

- Dedupe uses a key mark, a `Source-key:` line or a `filed` state row (`_maintain_write.py:230-241,477`). A `filed` row hides a defect for good when its prompt was deleted or its PR closed unfixed.
- Stale generated drafts are never closed: 3 of the 5 `maint_*` drafts in Mind on 2026-11-29 name a key the boards no longer list.
- A failing gate seen only in timing events is dropped silently.
- The repo-claim gate (`_orchestrator.py:2222-2325`) turned away 64 backlog drafts on 2026-11-29 and 0 maintenance tasks. The digest mixes the two counts.

## Build

- Re-file when a `filed` key's prompt is gone (deleted, or its PR closed unfixed) and the key is still listed by its board.
- Close generated drafts whose key has cleared from every board, with a one-line reason. Only drafts the writer generated (`Source-key:`), never a human-written prompt.
- List a failing gate seen only in timing events as a finding, or at least as a line in the brief.
- In the digest, count claim conflicts for maintenance tasks separately from backlog drafts.

## Witness

The 3 stale `maint_*` drafts are closed with a reason. A deleted prompt's key is re-filed on the next run. Tests for each rule fail on base and pass on the head.

## Not in this slice

- The `judge` gate, caps and sizing: M1.
- New sources: M3b, M4–M7.
- The two already-filed drafts `maintenance_writer_stem_collides_with_complete.md` and `close_out_carries_source_key_into_record.md`; they stay separate.

## Human decisions that apply (all approved 2026-11-29)

1. `judge` maintenance runs in every maintenance shift and stops at a PR for `/prm` (so this slice is `judge`).
