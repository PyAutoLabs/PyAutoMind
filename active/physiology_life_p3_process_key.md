# Physiology and Life phase 3: the process key, and Growth and Homeostasis as modules…

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
- PyAutoMind
Themes:
- autonomy
- orchestration
Difficulty: large
Autonomy: supervised
Priority: high
Status: issued (PyAutoBrain#829)
Filed: 2026-12-07
Issued: 2026-12-07
Epic: physiology-life
Phase: 3
Consequence: judge
Witness: every existing `tests/test_orchestrator_*.py` suite passes unchanged, and a replay of two recorded slots (one dev, one maintenance; e.g. 2026-12-06-pm and 2026-12-03-pm) gives identical picks and an identical digest apart from the new `process` tags; every event in a fresh fake-shift `events.jsonl` carries `process`; a brief with no `process:` line reads as before (a `maintenance:` block means `homeostasis`, any other brief `growth`); `python3 bin/physiology_sync.py --check` stays clean
Review-minutes: 30
Unattended: never
Lane: local-dev

## Why

Phase 2 (record `complete/2026/12/physiology-life-p2.md`, PyAutoBrain#828) gave the
Physiology layer one source, `config/physiology.yaml`, and put the paired names on every
page. The shift loop still does not know which process it is running: Growth (dev
orchestrator) and Homeostasis (maintenance orchestrator) are told apart only by whether the
brief has a `maintenance:` block (`_brief.is_maintenance`), and no event, counter or digest
section says which process it belongs to. Phase 4 (Life's reflexes) and phase 6 (one brief,
several processes) both need that tag. The epic ledger is
`draft/feature/pyautobrain/physiology_life_epic.md`; read "Design → The process key and
contract" and "Risks" (phase 3 destabilising the tick) first.

## What the code says today (surveyed 2026-12-07)

- The tick is `agents/conductors/batch/_orchestrator.py`; it branches on maintenance in
  about 10 places (own-work releases, answered restarts, generated drafts), and
  `_digest.py` in about 11. `_events.py` writes `events.jsonl` (schema 1) from the tick's
  result and `counters.json`; neither has a process field.
- Growth's work lives in `_batch.py` (the planner, the queue dip, the backlog reach).
  Homeostasis's lives in `_maintain.py`, `_maintain_write.py`, `_green.py` and
  `_board_delta.py`.
- `config/physiology.yaml` already names each process, its `sources`, `executor`,
  `merge-tiers`, `board` and `goals-prefix` (empty for Growth until this phase).
- `_status.process_label(text)` reads a record as Homeostasis or Growth for the Mind
  dashboard label (phase 2).

## What to build

1. **The `process` key.** An optional `process:` line in the brief
   (`growth` | `homeostasis`, validated against the live processes in
   `config/physiology.yaml`). Absent, it is derived exactly as phase 1 ruled. A
   `process: homeostasis` brief with no `maintenance:` block, or the reverse, is a brief
   error. `batch brief --new` writes the line.
2. **Tags.** `process` on every event `_events.py` writes, as an optional field of schema 1
   (no `SCHEMA` bump: `test_orchestrator_events.py` pins `v == 1`, and the suites must pass
   unchanged), in `counters.json`, and one `Process:` line under the digest heading (one
   process per shift until phase 6). Tagging only: no pick, cap, merge or close decision
   changes.
3. **The two process modules behind one contract.** A small package (for example
   `agents/physiology/`, never a bare `life` identifier) with one module per live process.
   Each answers the contract questions: where candidates come from, what it admits and may
   merge, which executor runs its work, its digest section. In this phase each answer
   **delegates to the existing function** in `_batch.py` or `_maintain*.py`; nothing is
   moved out of `_orchestrator.py` and the tick does not call the modules for decisions
   yet. The contract's merge answer must equal the registry's `merge-tiers` (a test).
4. **Registry.** Fill `goals-prefix` for Growth if the brief grows one; point `code:` at the
   new modules; `bin/physiology_sync.py --check` stays clean.
5. **Dashboard.** `_status.process_label` reads the `process:` key first and falls back to
   the phase 1 reading.
6. **Mind.** `batches/AGENTS.md` documents the `process:` key (phase 1 left a note promising
   it).

## Boundaries

- Tagging change. Do not restructure `_orchestrator.py`; any line touched there only adds a
  tag. The tick rule (AUTONOMY.md "The tick rule") holds: decisions stay in conductors and
  processes.
- No change to the end-at-deliverable hook or any systemd unit. No Life runtime (phases 4
  and 5). Metabolism and Adaptation stay `planned` and are not built.
- Never a bare `life` identifier in code. Always pair the names in prose.
- Targets an organ: runs from a chat with `--auto`, never inside a shift. `judge`: the merge
  is the human's `/prm`.
- The replay needs the recorded slot directories on the laptop, hence `Lane: local-dev`.
- Tests in organ repos use synthetic repo names (CI tenant firewall).

<!-- filed 2026-12-07 by the phase 2 session after /prm, from the epic ledger's phase 3 row and a survey of PyAutoBrain main 26decf6 -->
