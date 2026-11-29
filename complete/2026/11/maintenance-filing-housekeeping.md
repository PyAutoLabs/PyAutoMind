Merged PyAutoBrain#773 on 2026-11-29 (human `/prm`). Slice M8 of the maintenance scope review (PyAutoBrain#769); issue PyAutoBrain#772.

The maintenance writer's filing state now stays honest. Before this, a `filed` state row hid a defect for good once its prompt was deleted or closed unfixed. Generated drafts whose key had cleared were never closed. A failing gate seen only in timing was dropped silently. And the digest mixed repo-claimed backlog drafts with maintenance drafts.

Now:
- **(a) Re-file.** A `filed` row stops blocking once its prompt has been gone from `draft/` and `active/` for 24 h (`gone_since`) and a fresh read still lists the key. The keep-Heart-green lane falls through to the same rule. Any new draft whose key a `complete/` record carries names those records (up to 3, newest month first).
- **(b) Close stale generated drafts.** A draft with a `Source-key:` and the writer's mark is closed when no usable read has carried its key, in any status, for 24 h (`maintain.json` `absent`; a reappearing key resets it). So a grey or stale row keeps the draft.
  - A draft claimed in `active.md` is never closed.
  - The close writes a `complete/` record with a one-line reason (never overwriting), then deletes the draft. It runs only when `write_hold` allows, and leaves both uncommitted.
  - The brief lists closes under `### Closed (N)`.
  - Only `batch maintain --file` and the maintenance brief close drafts; the keep-Heart-green lane passes `close=False`.
- **(c) Failing gates.** A failing gate in the timing source becomes a `ci:<repo>:<workflow>` finding, unless a `ci_status` row in a known status (red, yellow or green, repo-level included) covers it. Its draft gets a gate-failure re-check.
- **(d) Digest split.** "Repo claimed on Mind origin/main" counts backlog and maintenance drafts apart, via `backlog_gates.origin_generated`.

Evidence:
- **Tests:** 43 new tests fail on base `04d787a`. Suite: 3045 passed, 3 skipped. CI 2/2 GREEN at `729826c`; merged as `f801819`.
- **Review:** an independent Opus review found FINDINGS. Its two should-fixes were a grey row's draft being closed and the green lane never re-filing; there were also three nits. All were fixed in `729826c`; the re-review was CLEAN.
- **Live-board replay** on a scratch Mind: the T0 run records exactly `ci:PyAutoNerves:Nerves Board` and `ci:PyAutoHands:Dashboard` absent. Nothing closes at T+23h; both close at T+25h. A deleted prompt is re-filed at T+25h. The grey `ci:PyAutoMemory:Queue actions` draft is kept.
- **Heart:** the published feed was GREEN, and Brain Tests on main passed. The scoped dev-ship gate read STALE only because the cloud session had no local Heart state.

Still open:
- **Witness, live half:** the next maintenance run with `--file` and `--home` into a Mind worktree records the absences. A run at least 24 h later closes the stale generated drafts (today 2). Without `--home` the clock restarts every brief.
- **Residual, by design:** a row that stays grey keeps its draft open, and a rule (c) draft whose gate is only slow stays open until its `ci_timing` row clears.

Unblocks M3b, then M4, on PyAutoBrain, one at a time.

## Original prompt

# Maintenance M8: filing housekeeping

Type: feature
Target: pyautobrain
Repos:
- PyAutoBrain
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-11-29
Issued: 2026-11-29
Epic: autonomous-orchestrators
Phase: 14
Consequence: judge
Witness: the 3 stale `maint_*` drafts are closed with a reason; a deleted prompt's key is re-filed on the next run; the new tests fail on base
Review-minutes: 15
Lane: local-dev
Unattended: ready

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
