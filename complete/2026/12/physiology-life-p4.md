- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/831
- completed: 2026-12-08
- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/832
- library-pr: https://github.com/PyAutoLabs/PyAutoMind/pull/628
- epic: physiology-life, phase 4 (ledger `draft/feature/pyautobrain/physiology_life_epic.md`)
- tier: glance (declared), merged on the human's /prm because it adds a public name; Brain c74abc1, Mind cc78fed. CI GREEN 3/3 on Brain; Mind 3 success + 1 skipped (drift)
- summary: |
    Life (master orchestrator) got its first half: eight deterministic, report-only reflexes in `agents/physiology/_reflexes.py`. They are watcher-silent, idle-with-room, refusal-repeats, worker-blocked, mind-checkout, ledger-stuck, early-close-held and token-burn.
    Each episode writes one `anomaly:<reflex>:<subject>:<since>` event with `needs_you` false, so no shift-issue comment is posted. The digest gains a reflex section. `pyauto-brain physiology reflexes [--replay <slot>]` reports them live or on a recorded slot.
    No reflex pauses, stops, parks, spawns or changes a pick, cap, merge or close decision. The watcher now judges early close before the tick's events are written; nothing `_record_events` writes is read by `early_close_ready`.
- decisions:
    - idle-with-room counts only candidates the shift could actually run (reviewer S1). This trades a possible miss for no false positives on a shift with nothing runnable.
- gates: Brain 3543 passed, 3 skipped; `tests/test_physiology_reflexes.py` 40 tests; no existing test file edited; physiology_sync --check clean. The independent Opus review returned FINDINGS (1 blocking, 5 should-fix, 5 nits); the blocker, S1–S5 and N1–N3 were fixed in d56daa2. Heart RED at the start_dev door under the human's development-only override.
- witness: PARTIAL, accepted by the human. The laptop replay ran on 2026-12-08 from the PR head. On 2026-12-06-pm, `early-close-held` fired at 12:42Z (3 tasks held) but `idle-with-room` did not, because no candidate was runnable after the S1 fix. `token-burn` also fired at 12:06Z for two workers (2.0×, 2.2×). On 2026-11-06-pm (the re-run), `worker-blocked` fired at 11:39Z. On 2026-11-06-am (control), nothing fired.
- traps:
    - `physiology reflexes --replay` from a checkout outside the workspace needs `PYAUTO_ROOT=<workspace>`, or the sizing import fails looking for `PyAutoMind/repos.yaml` beside it.
    - The orchestrator home on the laptop is `~/Code/PyAutoLabs-wt/.orchestrator/`. The 2026-11-06 re-run is the `-pm` slot.
    - A ledger row ending in two blank lines fails `test_the_real_registries_round_trip_through_split` (Spawn Drift / privacy).
- follow-ups:
    - Phase 5 (Life acts) must bring the two dated amendments to the human first.
    - Whether idle-with-room should see the 12-06-pm kind of stall is a possible later tuning; early-close-held covers it today.

## Original prompt

# Physiology and Life phase 4: Life's reflexes, report-only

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
Status: issued (PyAutoBrain#831)
Filed: 2026-12-07
Issued: 2026-12-07
Epic: physiology-life
Phase: 4
Consequence: glance
Witness: a replay of slot 2026-12-06-pm raises the "no live workers while budget and time remain" reflex before the 12:42Z early close, and a replay of the 2026-11-06 re-run (pilot live shift 1, PyAutoMind#543) raises the blocked-worker reflex; on synthetic slots each of the eight reflexes fires on its fault and stays silent on a clean shift; every existing `tests/test_orchestrator_*.py` suite passes unchanged apart from the one sample added to `test_every_kind_is_written`; no pick, cap, merge, park or close decision changes
Review-minutes: 30
Unattended: never
Lane: local-dev

## Why

Phase 3 (record `complete/2026/12/physiology-life-p3.md`, PyAutoBrain#830) tagged every
event, `counters.json` and the digest with the process. Life (master orchestrator) has two
halves (epic ledger `draft/feature/pyautobrain/physiology_life_epic.md`, "Human
decisions"): *reflexes*, deterministic health checks with no LLM in them, and *attention*,
a session started only when a reflex fires (phase 5). This phase builds the reflexes and
lets them **report only**: each writes an `anomaly` event with its evidence and a line in
the digest. Nothing acts on them yet. Read the ledger's "Design → Life: reflexes" and
"Risks" first.

The two witness cases are real failures that no check caught. On 2026-12-06-pm the shift
closed early at 12:42Z with budget and time left and nothing running. On the 2026-11-06
re-run worker 688a2540 sat about 70 minutes on an EnterWorktree permission prompt
(`complete/2026/11/live-shift-worker-gaps.md`).

## What the code says today (surveyed 2026-12-07, PyAutoBrain main 6ab6e0a)

Paths are under `agents/conductors/batch/` unless noted.

- **One funnel for events.**
  - `_orchestrator._record_events` → `_events.record_tick`. Every path goes through it: an open tick, `finish_shift`, the late sweep and `close_early`.
  - `record_tick` must make no subprocess or network call (`tests/test_orchestrator_events.py:131`).
  - `steer-unread` (`_events.py` ≈508) is already a reflex in all but name: a streak kept in `events.state.json`, emitted after 3 ticks.
- **The watcher.**
  - A systemd user timer (1 min) runs a oneshot tick. Each open tick appends its full result to `<slot>/tick.log`, and that is the only heartbeat.
  - A dead watcher cannot report itself.
  - `_watch.stream` (the cockpit's `batch watch --stream`) and `_watch.snapshot` (`batch watch --once`, the status comment) already read the slot from outside. Neither compares tick age to the window.
- **What each reflex can already see:**
  1. Liveness: the last `tick.log` `at`, the stale `tick.lock` (`LOCK_TTL_S` 600) and the window (`review_at`).
  2. No live workers: the result's `live`, `refused` and `startable`; `counters` tokens, `token_budget` and sessions against `max_sessions`; `review_at` in `_event_info`. The token figures are not in the tick result today.
  3. Repeating refusal: `counters["refusals"]` (`_digest.note_refusals`, per task and class, with first and last time). Nothing measures consecutive ticks.
  4. Blocked worker: `AgentsView.state` gives `blocked`. `_reap` keeps `blocked_seen` and `stalled_s` and parks after `STALL_GRACE_S` (900 s). A reflex adds an earlier report, not a second park.
  5. Mind checkout: `counters["origin_fetch"]` (ok and error). There is no dirty-tree or behind-origin check anywhere. `_batch.survey` reads the working tree.
  6. Ledger ops set aside: `result["ledger"]`, with `set_aside` and `held`. `_events._impaired` already reports set-asides; `deferred` ops and op age are silent.
  7. Early close with tasks held: `early_close_ready` (`_orchestrator.py` ≈4361) runs after `_record_events`. The holds (`park_holds_in_grace`, `_park_holds`, `prm_waits`, the `final` refusals) are not in the result.
  8. Token burn: `counters["usage"][key]` has `total` against `reserve` per session (`default_token_reserve`, `worker_token_estimate`). There is no per-tick time series.
- **Digest:** `_digest.build` ends with Counters, then the caps, workers, refusals and `report_lines(slot)`. `SECTIONS` and `validate` guard the required headings.
- **Replay precedent:** `test_replay_of_shift_b…` (`tests/test_orchestrator_events.py` ≈262) feeds a recorded `tick.log` and `counters.json` into `record_tick` line by line. There is no CLI replay tool.

## What to build

1. **`agents/physiology/_reflexes.py`**, pure functions with no I/O beyond reading slot files and no bare `life` identifier.
   - One detector per reflex. Each has a named set point in one table (`SET_POINTS`) and returns anomalies of the form `{reflex, subject, since, evidence}`.
   - The table belongs to Life (master orchestrator). The registry is unchanged unless the set points move there cleanly.
   - Reflexes 2 to 8 run inside the tick. Reflex 1, watcher liveness, is a function of `(slot, now)` for outside readers.
2. **The `anomaly` event.**
   - Added to `_events.KINDS` and derived in `record_tick` after the existing derivers, with its streaks in `events.state.json`.
   - Key `anomaly:<reflex>:<subject>:<since>`, so one episode is one event; `needs_you` False (no shift-issue comment).
   - The line names the reflex in words and the set point crossed; the evidence goes in extra fields under the existing trim rules.
3. **Facts the tick must hand over.** Where a reflex needs data the result lacks, the tick adds it to its result as a fact, never as a decision:
   - token used, committed and budget;
   - the early-close holds, computed where `early_close_ready` already computes them;
   - the Mind checkout's dirty and behind state, from one cheap git read per N ticks.
   - Any line touched in `_orchestrator.py` only adds a field.
4. **The outside liveness check.** `_watch.snapshot` and `_watch.stream` say "no watcher tick for N min (set point M) while the window is open". It is shown, not written as an event: the watcher may be dead.
5. **Digest.** A `### Reflexes` section after the existing tail: one line per anomaly episode, or "none fired". `validate` keeps passing for a digest without it (old slots).
6. **Replay.** `pyauto-brain physiology reflexes --replay <slot dir>` feeds a recorded `tick.log` and `counters.json` through the tick reflexes and prints the anomalies with their tick times. It is read-only and needs no watcher. The laptop witness runs it on the two recorded slots.
7. **Docs and Mind.**
   - `docs/concepts/physiology.md` and `ORGANISM.md`: Life's reflexes, report-only.
   - Batch `AGENTS.md`: the `anomaly` kind and the slot files.
   - The epic ledger's phase row.

## Boundaries

- **Report-only.** No reflex pauses, stops, drops, parks, spawns, comments or changes a cap, pick, merge or close decision. Attention (sessions, the repair-op allowlist, `interventions.jsonl`) is phase 5.
- No change to the end-at-deliverable hook or any systemd unit. Schema stays v1 (`test_orchestrator_events.py` pins `v == 1`).
- `record_tick` stays free of subprocess and network calls; the git read lives in the tick.
- Never a bare `life` identifier in code; always pair the names in prose ("Life (master orchestrator)"). "Vitals" stays the Heart-reading faculty's word; these are reflexes.
- **Targets an organ:** runs from a chat with `--auto`, never inside a shift.
- **Merge:** the declared tier is `glance`, but adding a public name (`pyauto-brain physiology reflexes`) makes the merge the human's `/prm`.
- Tests in organ repos use synthetic repo names (CI tenant firewall).
- The replay of real slots needs the recorded slot directories on the laptop, hence `Lane: local-dev`.

<!-- filed 2026-12-07 by the phase 3 session after /prm, from the epic ledger's phase 4 row and a survey of PyAutoBrain main 6ab6e0a -->
