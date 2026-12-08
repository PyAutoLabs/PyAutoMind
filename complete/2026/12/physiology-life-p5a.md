- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/833
- completed: 2026-12-08
- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/834
- epic: physiology-life, phase 5a (ledger `draft/feature/pyautobrain/physiology_life_epic.md`)
- tier: judge (declared), merged on the human's /prm; Brain 48ebad8. CI GREEN 3/3
- summary: |
    Renamed the master orchestrator to Autonomic (master orchestrator) (human, 2026-12-08). Life now names the physiological processes running together; Consciousness is reserved for future autonomous goal-setting and reflection. Registry key `life` → `autonomic`; generated blocks, board and router follow; the AUTONOMY.md section is "Autonomic (master orchestrator) and its interventions — 2026-12-07" with a dated rename note.
    Wrote the human's amendments A1 ("Shift brief = launch") and A2 ("The watcher's network surface"), 2026-12-08. The never-list now says an attention session opens no fix PR.
    Added `agents/physiology/_attention.py` (allowlists, budget, wants_session, the bounded `interventions.jsonl` record), the brief keys `attention:` (default on), `attention-cap:`, `attention-tokens:` with `brief --check`, `agents/physiology/` in `SELF_PATHS`, and the digest Interventions table with the two-or-more-shifts finding. Nothing acts: the tick is unchanged.
- decisions:
    - `attention:` defaults to on, per the spec ("off until the amendments are ruled, then on").
    - The steering marker is `who: autonomic` (the ruling's `who: life`, renamed).
    - The ORGANISM heading "Physiology: processes and Life" is kept; Life there now means the processes.
- gates: full suite 3636 passed, 1 skipped (task worktree); 91 tests in tests/test_physiology_attention.py; existing tests edited only for the rename; physiology_sync --check clean. Independent Opus review FINDINGS (0 blocking, 4 should-fix, 5 nits), all fixed in be9e2b9. Heart: dev-ship gate GREEN for PyAutoBrain; organism RED (release integrate), shown not blocking; human dev-only RED override for phase 5 also recorded on #833.
- witness: PASS — the 5a witness is unit-level (amendments present as ruled, allowlists, caps, digest table, brief keys, SELF_PATHS) and its tests are in the suite above; no session is started.
- traps:
    - `tests/test_workspace_root.py::test_root_resolves_beside_this_checkout` fails on main in the canonical checkout only (the resolver finds a `.pyauto-root` marker); it passes in a task worktree. Filed as a separate task suggestion.
- follow-ups:
    - Phase 5b (attention acts): `draft/feature/pyautobrain/physiology_life_p5b_attention_acts.md`.
    - `_brief._own_files` does not refuse a bare physiology file name (e.g. `_reflexes.py`) without its path.

## Original prompt

# Physiology and Autonomic phase 5a: the attention doctrine and record (nothing acts)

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
Status: issued (PyAutoBrain#833)
Filed: 2026-12-08
Issued: 2026-12-08
Epic: physiology-life
Phase: 5a
Consequence: judge
Witness: AUTONOMY.md carries amendments A1 and A2 dated 2026-12-08 exactly as ruled; `_attention.py` unit tests pin which reflexes earn a session, the caps and sub-budget arithmetic, and the repair-op allowlist (anything off it refused); a synthetic `interventions.jsonl` renders the digest Interventions table and the two-or-more-shifts finding; `brief --check` accepts and rejects the new keys; `SELF_PATHS` covers `agents/physiology/`; no session is started and every existing `tests/test_orchestrator_*.py` and `tests/test_physiology_reflexes.py` suite passes unchanged
Review-minutes: 45
Unattended: never
Lane: local-dev

## Why

Phase 4 (record `complete/2026/12/physiology-life-p4.md`, PyAutoBrain#832) gave Autonomic
(master orchestrator) its reflexes: eight deterministic, report-only health checks that
emit `anomaly` events. Its laptop replay caught the 2026-12-06-pm early close and the
2026-11-06 blocked worker, but only after the fact. Phase 5 builds the other half,
*attention*: a short session started only when a reflex fires, which diagnoses, acts
through the steering commands and a fixed list of reversible repairs, writes one
intervention record, files one keyed bug draft and ends. The doctrine is AUTONOMY.md
"Autonomic (master orchestrator) and its interventions — 2026-12-07". Until the two dated
amendments below are ruled, nothing in that section is granted, so this phase brings
them to the human first. The next test shift runs after this phase, with Autonomic
supervising one process.

## Rulings (human, 2026-12-08)

- **Rename.** The master orchestrator is **Autonomic (master orchestrator)**; **Life** names the processes running together; **Consciousness** is reserved for future autonomous goal-setting and reflection. Folded into 5a: the AUTONOMY.md section becomes "Autonomic (master orchestrator) and its interventions", the registry key `life` becomes `autonomic`, and docs and tests follow. The epic slug and filenames stay.

The human approved this plan and ruled both amendments as drafted, and the 5a/5b split.

- **A1 — "Shift brief = launch", amendment 2026-12-08.** The brief's grant also covers
  starting attention sessions, only on a fired worker-blocked, mind-checkout,
  early-close-held, idle-with-room, ledger-stuck or refusal-repeats reflex (never
  watcher-silent or token-burn); at most `attention-cap:` per shift (default 3), from an
  `attention-tokens:` sub-budget (default 10% of `token-budget:`) carved out of the total,
  never added to it; each session capped at 20 minutes and 150k tokens, which the watcher
  enforces by stopping it. Steering it may issue: `pause`, `resume`, `drop`, `cap`, `kill`,
  `stop`, `clear-sweep`; never `add`. `attention: off` keeps the shift report-only. The
  existing revert condition stands.
- **A2 — "The watcher's network surface", amendment 2026-12-08.** No new network call by
  the watcher (starting an attention session is dispatch). Attention steering travels
  through a slot file applied as `who: life`, never a GitHub comment, so the human-login
  steering rule is unchanged. An attention session makes no GitHub write (no comment, PR,
  label or review); its only network act is the Mind refetch repair, inside the writer's
  existing 10-minute cadence. Interventions reach the human in the existing digest.
- The witness's first fault is a branchless claim row that still holds a repo (a `filed`
  row already holds nothing). Mid-shift organ fix PRs stay out of phase 5.

## What the code says today (surveyed 2026-12-08, PyAutoBrain main c74abc1)

- Spawning: `RealSpawner.spawn` / `spawn_closeout` in `agents/conductors/batch/_orchestrator.py`
  (`session_command`, `closeout_command`, `settings_args` + `worker_env`, `WORKER_MODEL`
  opus / `WORKER_EFFORT` medium). `FakeSpawner` and the tests' `FakeClaude`/`NoSpawn`
  cover them. No hard per-session token cap exists: `_measure(kind=…)` reads usage after
  the fact; time is bounded by policy constants and `claude_stop`.
- Steering: `_apply_command(slot, counters, cmd, arg, who, at, known, ctx)` is
  GitHub-free; `_steer` is the GitHub reader (human login only). Called from `_tick_body`.
- Repairs: branchless claim row → Mind-writer `drop-section` op on `active.md`
  (`_mind_writer.py`, `queue_op`); stale lease → `leases/<task>.done` marker reaped by
  `_reap`; refetch → `_mind_writer.fetch`; brief exclude → no writer, but `_brief.effective`
  already overlays `counters["caps"]`/`["added"]`; re-kick → append to `kick_path()`.
- Drafts: `_maintain_write.py` files `Source-key:` drafts through a guarded Mind worktree,
  not the shift's Mind writer, and never counts a repeat up.
- Reflexes: `agents/physiology/_reflexes.py` (`tick_anomalies`, `key_of`); recorded by
  `_events._anomalies` from `_orchestrator._record_events`; `_tick` computes
  `early_close_ready` → `early_close_holds` → `_record_events` → `close_early`.
  `_record_events` does not return the new anomalies.
- Digest: `_digest.reflex_lines` renders the Reflexes section outside `SECTIONS`.
- Organ rule: `_brief.SELF_PATHS` names `agents/conductors/batch/` but not
  `agents/physiology/`, so Autonomic's own code is not yet the shift's own code.

## What to build

Nothing in 5a starts a session or applies a repair: the tick is unchanged. 5b wires it in.

1. `agents/physiology/_attention.py` — the decisions, outside the tick: which fired
   anomalies earn a session (worker-blocked, mind-checkout, early-close-held,
   idle-with-room, ledger-stuck, refusal-repeats; never watcher-silent or token-burn),
   the per-shift intervention cap and token sub-budget, the repair-op allowlist fixed in
   code, the `interventions.jsonl` row schema, and the bug-draft op.
2. Digest: an **Interventions** table (row, reflex, action, outcome, draft) for the
   human's right / wrong / should-have-asked rulings, and a finding for a source key
   intervened on in two or more shifts.
3. Brief keys: `attention: on|off` (default off until the amendments are ruled, then on),
   `attention-cap:` and `attention-tokens:`; `brief --check` validates them.
4. `SELF_PATHS` gains `agents/physiology/`.
5. Doctrine: the two dated amendments in AUTONOMY.md, plus `agents/physiology/AGENTS.md`,
    `ORGANISM.md` and `docs/concepts/physiology.md`.

## Boundaries

- The tick stays deterministic: it computes reflexes, applies queued ops and commands,
  and starts sessions. Judgment lives in the attention session and `_attention.py`.
- The never-list in AUTONOMY.md stands whole: no merge beyond the tiers, no Heart ack,
  no force flag, no raised totals, no dotfiles, no other campaign's RAL jobs, no organ fix
  merged mid-shift.
- Attention sessions make no GitHub write: no comment, label, PR or review.
- Not in scope: mid-shift organ fix PRs, the multi-process brief and `/shift` (phase 6),
  widening to merges (phase 7).
