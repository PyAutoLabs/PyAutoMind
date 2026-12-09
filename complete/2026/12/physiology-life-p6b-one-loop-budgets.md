Merged 2026-12-09 on the human's /prm: PyAutoBrain#842 (194e1eb2c). Issue PyAutoBrain#841. Tier judge.

## What shipped
- The 6a multi-process gate is lifted: a brief with Growth and Homeostasis blocks runs in one shift loop.
- Per-process ceilings for tokens (net of `attention-tokens:`), sessions and merges from each `share:`, by largest-remainder rounding (`agents/physiology/_allocate.py`), enforced in the spawn loop and in `_merge_slots`; `max-workers` stays shift-wide. Refusal reasons name the process.
- Ruling 3 library contention in the planner (`_batch.contention_order`) and the spawn order: brief-named tasks first, then the process furthest below its share; one worker per library.
- The deterministic allocator moves an idle process's unspent remainder of a refused budget to the process refused by its own ceiling, which gets one more spawn pass in the same tick; a `reallocated` event, `counters["reallocations"]` and a digest row per move; no total raised.
- The early close also waits while the allocator could still move budget to a refused task. `brief --check` warns when a share rounds to 0 sessions.

## Witness
1. Fake two-process shift (growth 70, homeostasis 30, stub workers): both run in one loop, never two workers on one library, each within its ceilings; a real-spawner test shows a token-share refusal naming the process.
2. Growth's 7th task refused by its share; next tick idle Homeostasis's unspent session moves and the task starts; one `reallocated` event, one digest row, sessions total stays 8.
3. 6a replays and a dry single-process spawn-loop shift: zero diff between b629952 and the branch.
4. Orchestrator/physiology/batch suites and `test_brief_processes.py` 1062 passed (only the 6a gate test changed, as planned); full suite 3745 passed, 1 skipped.

## Build decisions (accepted by the human 2026-12-09)
1. Only the refused budget moves (a session refusal moves sessions only), one event per move.
2. Merge-cap budget does not yet move in practice: a close-out refused by its process's merge cap stays refused, so no merge refusal feeds the allocator. **Follow-up for 6c or later.**
3. The allocator runs after the first spawn pass, with one more pass for the receiver.
4. Ruling 3 also in the planner; with both contending tasks named, the process further below its share wins.
5. Idle = no live worker and nothing waiting (startable, own-share refusal, re-dispatch, park, /prm wait, `max-workers` wait).
6. Event field `budget` (not `kind`); per-worker reserve is the larger of shift and process share; share refusals count like cap refusals in the reflexes.

Deferred: `/add <task> <process>`, `/cap … <process>`, per-pick Heart stale exemption.

## Next
Phase 6c, the `/shift` door; carry the merge-cap reallocation follow-up and the deferred items above into its prompt.

## Original prompt

# Physiology and Autonomic phase 6b: one loop, per-process budgets and deterministic reallocation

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
Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/841
Epic: physiology-life
Consequence: judge
Witness: (1) a fake two-process shift (growth 70, homeostasis 30; `PYAUTO_ORCHESTRATOR_FAKE` stub workers) runs both processes in one loop with no double library claim, and each process's token, session and merge totals stay within its share; (2) in the same harness Homeostasis runs out of startable work, the allocator moves its unspent share to Growth, which then starts a task its own share had refused, with one `reallocated` event and one digest row, and no shift total raised; (3) the 6a replays of 2026-12-08-pm (Growth) and 2026-12-03-pm (Homeostasis) still give zero diff; (4) every existing `tests/test_orchestrator_*.py`, `tests/test_physiology_*.py`, `tests/test_batch_*.py` and `tests/test_brief_processes.py` suite passes unchanged
Review-minutes: 30
Unattended: never
Lane: local-dev
Session: suggested Opus 5.5 at high effort, as for 6a (human to confirm at launch)

## Request (human, 2026-12-09)

"Write 6b prompt", after 6a merged (PyAutoBrain#840 + PyAutoMind#630, issue PyAutoBrain#839,
record `complete/2026/12/physiology-life-p6a-process-blocks.md`). Phase 6 of the epic (ledger
`draft/feature/pyautobrain/physiology_life_epic.md`): the epic's clause is "Process blocks
with budget shares; reallocation. *Witness:* a fake two-process shift with no double library
claim and budgets held." 6a delivered the blocks, the per-record rule and the tagging; this
phase turns on running them together. 6c (the `/shift` door) follows when this merges.

## Human rulings (2026-12-09, binding for 6a-6c)

1. **One share for all budgets.** Each process block's `share:` applies alike to
   token-budget, sessions and merge-cap. Shares sum to at most 100, carved out of the
   totals (like `attention-tokens:`), never added to them.
2. **Reallocation is deterministic.** A rule in a physiology module (not the tick, not an
   attention session) moves an idle process's unspent share to a process that still has
   startable work. It never raises a total. Each move is an event and a digest row.
3. **Library contention: Growth's named tasks first.** When two processes want one
   library, a task the human named in the brief wins; otherwise the process furthest
   below its share goes first. One worker per library either way.
4. **Review-minutes stay one budget** for the whole shift. The digest shows each
   process's forecast minutes against that one total.

## 6a decisions this phase inherits (accepted by the human, 2026-12-09)

- `pick_record.process` and the Interventions process column appear only for multi-block
  briefs; single-process output stays byte-identical. Keep it so.
- The Homeostasis Heart stale exemption holds only when every block is Homeostasis.
  **Revisit here:** with picks in hand, decide per pick (a Homeostasis pick may launch
  under STALE, a Growth pick may not), or keep the whole-brief rule; say which in the plan.
- An `/add`ed task joins the Growth block. **Revisit here:** whether `/add <task>
  <process>` is worth adding now or stays for 6c.
- Shift-wide events in a multi-process shift carry no process tag.

## Survey (2026-12-09, canonical Brain at b629952 after #840; spot-checked)

- **The gate to lift:** `brief_open` (`agents/conductors/batch/_orchestrator.py` ~1697)
  refuses `_brief.is_multi` briefs with `MULTI_PROCESS_REASON`.
- **The plan:** the tick's `plan()` closure (~2832) runs `_batch.plan(records, budget=…)`
  (`_batch.py` ~541) once over the whole brief. Since 6a `scope` decides each record by
  its own block (`_brief.py` ~1279), so one pass over a multi-block brief may already be
  the union of each block's admissions under the one review-minute budget (ruling 4).
  Verify that before writing a per-block planner; `_digest.process_forecast` exists.
- **The spawn loop** (~3010-3160): `max-workers`, `max-sessions` (with
  `REDISPATCH_SESSIONS` for a re-dispatch), the token budget and reserve
  (`default_token_reserve` ~1259, `_committed_tokens`, `counters["tokens"]`), each a
  shift-wide check that appends to `refused` and to `final` (cannot start this shift) or
  `startable` (could start on a later tick). Per-process checks go here, beside them.
- **Libraries:** `_library_holder` (~2384) and `_held_reason` keep one worker per
  library across live, parked and re-dispatch-pending tasks. Contention order (ruling 3)
  is the order `members` is walked (`sorted(d["members"], …)` ~3073), not a new lock.
- **Merge slots:** `agents/conductors/batch/_merge_slots.py` (`publish`, `take`, `room`,
  `_judge`) hold one `merge-cap` count per slot in `merge_slots.json` under a file lock.
  A per-process merge cap needs the process in `take`/`room` and a count per process.
- **Caps by chat:** `CAP_KEYS` (~3518), `_cap_ceiling` (~3757), `_cmd_cap` (~3776).
- **Early close:** `early_close_ready` (~5249) and `early_close_holds` (~5303) read the
  spawn loop's `startable`/`final` sets and the live leases.
- **Precedent for a carve-out:** `attention-tokens:` in `_brief.py` ~977-991 (a sub-budget
  of `token-budget`, checked by `brief --check`).
- **Totals:** `counters["processes"]` (`_digest.process_totals`) already sums each
  process's picks, sessions, tokens and merges each tick.
- **Physiology modules:** `agents/physiology/` holds `_contract.py`, `process_growth.py`,
  `process_homeostasis.py`, `_reflexes.py`, `_attention.py`; no allocator yet.
- **Fake shift harness:** `PYAUTO_ORCHESTRATOR_FAKE` (stub workers; `=attention` adds real
  attention sessions, PyAutoBrain#838) and `tests/_shift_fixtures.py`.

## Plan for 6b (sketch; the planning session refines it)

1. **Lift the gate.** `brief_open` admits a multi-block brief.
2. **Per-process ceilings.** A pure function gives each process its token budget,
   sessions and merge-cap from its share of the shift's totals (token budget net of
   `attention-tokens:`). Settle the rounding rule for whole sessions and merges (for
   example floor, with the remainder to the largest share) so ceilings never sum above
   the totals. Ceilings plus the allocator's moves live in `counters["processes"]`.
3. **Enforce them in the spawn loop.** Beside each shift-wide check, a per-process one
   for sessions and tokens (spend plus committed plus reserve against the process's
   ceiling), with refusal reasons that name the process. `max-workers` stays shift-wide.
   Merge slots take a per-process cap as well as the shift's.
4. **Contention order** (ruling 3): walk `members` with brief-named tasks first, then by
   the process furthest below its share (define the measure, such as tokens spent over
   ceiling), then today's order. `_library_holder` is unchanged.
5. **The allocator** (`agents/physiology/_allocate.py`, ruling 2): a deterministic, pure
   function of the counters and each process's startable set. A process with no live
   worker and no startable work is idle; its unspent share moves to the process that
   still has startable work (if several, a fixed rule chooses). It never raises a total
   and never moves spent or committed budget. The tick calls it and records each move as
   a `reallocated` event, a counters entry and a digest row.
6. **Early close** only when every process is done or starved and the allocator has no
   move left.
7. **Optional:** `/cap <key> <n> <process>`.
8. **Tests:** ceilings and rounding, per-process refusals, contention order, the
   allocator (idle, partial spend, nothing to move, never above a total), early close,
   and the witness harness. Use organ repos as fixture repos (tenant firewall); read argv
   after `--name` (CI's systemd-run scope).

Open questions for plan approval: the rounding rule; whether a reallocated share can
move back when the idle process gains work (a `/add`, an answered park); the
"furthest below its share" measure; the Heart stale exemption and `/add` revisits above.

Tier and merge mode: judge, so the human's /prm.

## Outline: 6c (its own prompt when 6b merges)

The `/shift` door: a skill that composes Growth and Homeostasis blocks
(`brief --new --processes growth=70,homeostasis=30`), runs `brief --check`, takes the
heart-ack and the human's Go, and pushes the brief as today. Consider folding in the
idle-watcher fetch from `draft/feature/pyautobrain/shift_launch_from_phone.md`.
