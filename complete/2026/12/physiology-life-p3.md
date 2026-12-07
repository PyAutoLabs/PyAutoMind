- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/829
- completed: 2026-12-07
- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/830
- library-pr: https://github.com/PyAutoLabs/PyAutoMind/pull/626
- epic: physiology-life, phase 3 (ledger `draft/feature/pyautobrain/physiology_life_epic.md`)
- tier: judge (declared), merged on the human's /prm; Brain 6ab6e0a. CI GREEN 3/3 (pytest 3.12, 3.13, docs-build)
- summary: |
    Added the brief's `process:` key and process tags. No pick, cap, merge or close decision changed.
    A brief may say `process: growth` or `process: homeostasis`. Without the line, a brief with a `maintenance:` block is Homeostasis and any other is Growth. `brief --check` refuses a value that is not a live process, or one that contradicts the brief's shape. `batch brief --new` and the maintenance brief writer emit the line.
    Every event (`process` field, schema still v1), `counters.json` and the digest's first line (`Process: …`) name the process. An event already at the 1024-byte record limit goes out untagged rather than trimmed. `_orchestrator.py` gained two tag lines and nothing else.
    `agents/physiology/` holds the generated `_physiology.py` (fifth physiology_sync target) and one `Process` contract with Growth and Homeostasis modules. They delegate to the existing survey and maintenance code; the watcher does not call them yet.
- decisions:
    - The tag stays outside the record trim budget, so adding it never shortens an event's text.
    - Growth's candidates are `survey`, the seam the watcher starts from, not the uncalled `planner_pool`.
- gates: Brain 3503 passed, 3 skipped; all 15 tests/test_orchestrator_*.py suites unchanged and passing; `brief --check` over every real and example Mind brief gave identical errors before and after the change; physiology_sync --check OK (5 entries, 5 blocks). The independent Opus review returned FINDINGS (2 plus 1 nit), all fixed. Heart RED at the start_dev door under the human's development-only override for phase 3.
- witness: the laptop slot-replay digest diff (2026-12-06-pm, 2026-12-03-pm; only the `Process:` line should differ) was left to the human under the split run. The cloud session did not observe it before the human's /prm.
- traps:
    - There is no tool that replays a watcher tick; a digest diff is the nearest witness.
- follow-ups:
    - Phase 4 (Life's reflexes, report-only) has no prompt yet.

## Original prompt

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
