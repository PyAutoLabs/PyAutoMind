Merged 2026-12-09 on the human's /prm: PyAutoBrain#840 (b6299523d) and the Mind doc companion PyAutoMind#630 (8394c9884). Issue PyAutoBrain#839. Tier judge.

## What shipped
- A `processes:` block in the shift brief (`growth:`, `homeostasis:`), each with `share:` and its own `tasks:`, `backlog:`, `scoped:`, `exclude:` and (Homeostasis) `maintenance:`. A brief without it is one process at share 100, as before.
- `brief --check` validates the blocks (mixed old/new keys, unknown or not-live process, process named twice, share outside 1-100 or over 100 in total, task in two blocks, `maintenance:` in the wrong block).
- `scope`, `released_here`, `/add` and the `_batch` dip and Heart-stale rules decide by each record's own block (`_brief.record_block` / `block_view`).
- Per-process tagging and accounting: `counters["processes"]`, `pick_record.process`, per-pick event process, per-process digest sections and an Interventions process column (the last three only for multi-block briefs).
- The tick refuses a multi-block brief ("multi-process briefs run from phase 6b"); `brief --check` accepts it.

## Witness
1. Replays of 2026-12-08-pm (Growth) and 2026-12-03-pm (Homeostasis), old code against new over copies of the slot records: zero diff lines across planner, scope, pick records, check verdict, status label, digest and events.
2. A growth 70 / homeostasis 30 brief passes `brief --check`; the tick refuses it and starts nothing.
3. Existing orchestrator/physiology/batch suites 1002 passed unchanged; full suite 3725 passed, 1 skipped; 40 new tests.

## Build decisions (accepted by the human 2026-12-09)
1. `process` on pick records and the Interventions process column appear only for multi-block briefs (single-process output stays byte-identical).
2. "Generated drafts only in Homeostasis" applies to unnamed drafts; Growth may still name a generated prompt.
3. Heart stale exemption only when every block is Homeostasis (6b may make it per pick).
4. An `/add`ed task joins Growth; unnamed records go to Homeostasis if generated, else Growth.
5. Top-level `tasks:`/`backlog:`/`scoped:` refused beside `processes:`; top-level `exclude:` holds in every block; shift-wide events in a multi-process shift carry no process tag.

## Next
Phase 6b (one loop, per-process budgets, deterministic reallocation, library contention per ruling 3), then 6c (the `/shift` door). Outlines are in the original prompt below.

## Original prompt

# Physiology and Autonomic phase 6a: process blocks in the brief, per-process tagging and accounting

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
Themes:
- autonomy
- orchestration
Difficulty: large
Autonomy: human-required
Priority: high
Filed: 2026-12-09
Issued: 2026-12-09
Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/839
Epic: physiology-life
Consequence: judge
Witness: (1) replays of two recorded single-process slots, 2026-12-08-pm (Growth) and 2026-12-03-pm (Homeostasis), give identical picks and digest apart from the new process fields; (2) a two-block brief (growth 70, homeostasis 30) passes `brief --check`, and the tick refuses it with a clear "multi-process briefs run from phase 6b" reason; (3) every existing `tests/test_orchestrator_*.py`, `tests/test_physiology_*.py` and `tests/test_batch_*.py` suite passes unchanged
Review-minutes: 30
Unattended: never
Lane: local-dev
Session: run at Opus 5.5, high effort (human, 2026-12-09)

## Request (human, 2026-12-09)

"Start phase 6", then: "give me a prompt so we can start this and dial up Opus effort to High for it".
Phase 6 of the epic (ledger `draft/feature/pyautobrain/physiology_life_epic.md`): the
multi-process brief and the `/shift` door. Split 2026-12-09 into 6a (this prompt), 6b
and 6c (outlined below; each gets its own prompt when its predecessor merges).

## Human rulings (2026-12-09, chat; binding for 6a-6c)

1. **One share for all budgets.** Each process block has `share: <percent>`, applied alike
   to token-budget, sessions and merge-cap. Shares sum to at most 100, carved out of the
   totals (like `attention-tokens:`), never added to them.
2. **Reallocation is deterministic.** A rule in a physiology module (not the tick, not an
   attention session) moves an idle process's unspent share to a process that still has
   startable work. It never raises a total. Each move is an event and a digest row. (6b)
3. **Library contention: Growth's named tasks first.** When two processes want one
   library, a task the human named in the brief wins; otherwise the process furthest
   below its share goes first. One worker per library either way. (6b)
4. **Review-minutes stay one budget** for the whole shift. The digest shows each
   process's forecast minutes against that one total.

Defaults taken by the planning session (the human may overrule at plan approval):
- Generated (`Source-key`) maintenance drafts are admissible only in the Homeostasis
  block, keeping the "keep them separate" rulings (PyAutoBrain#741, #762) per block.
- The Homeostasis Heart stale exemption (`_batch.py` ~2514) applies only to the
  Homeostasis block's picks.
- The digest gets one section per process when the brief has more than one, and the
  Interventions table gains a process column ("shift" when no pick is involved).

## Survey (2026-12-09, canonical Brain at 3019fb6; spot-checked)

- `_brief._keyed` keeps the first occurrence of a key, so a second `process:` or
  `maintenance:` block would be silently dropped: process names must be keys under one
  `processes:` block.
- `process:` is a scalar tag (`_brief.py` ~363-404); `is_maintenance` (~352) is a
  whole-brief boolean used by `scope` (~1020-1075), `released_here` (`_orchestrator.py`
  ~1960-2006), the waits-for map (~2866) and the digest.
- The process modules (`agents/physiology/_contract.py`, `process_growth.py`,
  `process_homeostasis.py`) exist but the tick and planner never call them (tagging only).
- One-process assumptions: `counters["process"]` (`_orchestrator.py` ~2771),
  `_event_info` (~4217), `Events.process` (`_events.py` ~151-169, 524), the digest
  `Process:` line (`_digest.py` ~1120, comment already names phase 6),
  `_status.process_label` (~78); `pick_record` (~6269) has no process field.
- Leases, `_library_holder`, merge slots, tokens and sessions are per slot, so two
  processes in one brief already share them safely; what is missing is per-process
  admission and accounting.
- Fixtures: `tests/_shift_fixtures.py`, `tests/test_orchestrator_dispatch.py` (~29-86),
  `tests/test_physiology_process.py` (~35-48, 103-130).

## Plan for 6a (no behaviour change for single-process briefs)

1. **Schema** (`_brief.py`, Mind `batches/AGENTS.md` key list): a `processes:` block under
   `brief:`, one key per process (`growth:`, `homeostasis:`), each with `share:` and its
   own `tasks:`, `backlog:`, `scoped:`, `exclude:` and, for Homeostasis, `maintenance:`.
   `processes_of(brief)` returns the blocks; a brief without `processes:` reads as one
   block with share 100 (today's `process:` / `maintenance:` shape).
   `block_view(brief, name)` gives a brief-shaped view of one block, so existing
   per-brief functions can run per block.
2. **Validator** (`check`): refuse `processes:` together with top-level
   `process:`/`maintenance:`; an unknown or not-live process; a share outside 1-100 or
   shares summing over 100; a task named in two blocks; a Homeostasis block without
   `maintenance:` or a Growth block with one.
3. **Per-record rule:** `scope` and `released_here` decide by the record's own block
   (via `block_view`), not the whole-brief `is_maintenance`. The riskiest step: the
   single-process replays are its witness.
4. **Tagging and accounting:** `pick_record` gains `process`; events take the pick's
   process; counters keep the scalar `process` for single-process slots and add
   `processes` and per-process token, session and merge totals (from `usage` rows via
   picks); `_status` and the digest show per-process sections when there are several.
   Interventions rows gain a process column.
5. **Gate:** the tick refuses a multi-block brief with a clear reason until 6b turns
   admission on. `brief --check` accepts it.
6. **Tests:** schema and validator cases, the per-record rule, tagging, and the witness
   replays. Use organ repos as fixture repos (tenant firewall); read argv after
   `--name` (CI's systemd-run scope).

Tier and merge mode: judge, so the human's /prm.

## Outline: 6b and 6c (each its own prompt later)

- **6b, one loop and budgets:** the plan is the union of each block's admissions; each
  share is enforced in the spawn loop (token reserve, sessions, a merge-cap per process
  in `_merge_slots`); library contention per ruling 3; a deterministic allocator
  (`agents/physiology/_allocate.py`) per ruling 2, with an event and a digest row; early
  close only when every process is done or starved and no reallocation is possible;
  optional `/cap … <process>`. Witness: the epic's phase 6 clause, a fake two-process
  shift with no double library claim, budgets held, and one reallocation.
- **6c, the `/shift` door:** a skill that composes Growth and Homeostasis blocks
  (`brief --new --processes growth=70,homeostasis=30`), runs `brief --check`, takes the
  heart-ack and the human's Go, and pushes the brief as today. Consider folding in the
  idle-watcher fetch from `draft/feature/pyautobrain/shift_launch_from_phone.md`.
