- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/835
- completed: 2026-12-08
- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/836
- epic: physiology-life, phase 5b (ledger `draft/feature/pyautobrain/physiology_life_epic.md`)
- tier: judge (declared), merged on the human's /prm; Brain 3019fb6. CI GREEN 3/3 on 6c18a8c
- summary: |
    Autonomic (master orchestrator) acts. When a reflex amendment A1 rules fires, the watcher starts one attention session (`spawn_attention`, `attention_template.md`, `autonomic:<key>`, own --settings) capped at 20 minutes and 150k tokens and stopped with `claude stop` at every end (report, cap, shift end, early close, STOP), with stop retries.
    Steering goes through a per-session slot file applied as `who: autonomic`: the ruled commands only, never `add`; Autonomic may only lower a `/cap` and only `/resume` its own pause. Five repairs: drop-branchless-claim (exact-text Mind-writer edit, refused on a duplicate slug), release-stale-lease (only once the session ended or was stopped; recorded `released`, never done), refetch-mind, add-exclude (a `counters["excluded"]` overlay), rekick-watcher.
    The tick writes one `interventions.jsonl` row and files or bumps one keyed draft (`draft-keyed` Mind-writer op, `draft/bug/pyautobrain/autonomic_<key>.md`, `Source-key:`, `Seen:`). A running session holds an early close; early-close-held earns one session per shift.
    Human ruling 2026-12-08: idle-with-room also counts a named task held by another task's branchless claim (`backlog_gates["origin_branchless"]`).
- decisions:
    - Narrowings beyond A1 sit in a dated "implementation note, narrowing only" after the ruled A1 text: a 50k-token floor, no session on an expired CLI login, none within the cap plus one tick of review-at, permission deny rules (gh, git push/fetch/pull/-C/remote, curl, wget, ssh, scp, the shift ledger script, web tools), no ledger dir / SSH agent / GitHub token in the session env, attention usage counted in token-budget.
- gates: full suite 3679 passed, 1 skipped locally; CI 3678 passed, 2 skipped; three-fault witness passes (stale claim, stale Mind, blocked worker: one row and one draft each, repeat bumps Seen:); phase-4 replays unchanged (12-06-pm token-burn x2 + early-close-held; 11-06-pm worker-blocked; 11-06-am none). Independent Opus review FINDINGS (2 blocking, 4 should-fix, 4 nits), all fixed in 8cf26b9. Heart: dev-ship gate GREEN for PyAutoBrain; organism RED (release integrate); human dev-only override for phase 5.
- witness: PASS (unit/fake-shift level). Not yet verified against a live `claude --bg`: the permission deny settings and the stripped session env; the next test shift is the first real check.
- traps:
    - CI wraps worker launches in a `systemd-run --scope` wrapper, so tests must read argv after `--name`, never a fixed index.
    - The tenant firewall refuses satellite repo names (PyAutoFit, PyAutoGalaxy, ...) in unlisted organ files, tests included; use organ repos as fixtures. The first failing test hides it, because the firewall step runs after the tests.
- follow-ups:
    - The next test shift, with Autonomic supervising one process (Growth), then phase 6 (multi-process brief and /shift).
    - `_brief._own_files` does not refuse a bare physiology file name without its path (from 5a).

## Original prompt

# Physiology and Autonomic phase 5b: attention acts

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
Status: issued (PyAutoBrain#835)
Filed: 2026-12-08
Issued: 2026-12-08
Epic: physiology-life
Phase: 5b
Consequence: judge
Witness: a fake shift with three injected faults — a branchless claim row that still holds a named task's repo (status other than `filed`; a `filed` row already holds nothing since `_claims.filed_not_started`), a stale Mind checkout, and a worker blocked on a prompt — keeps running, and each fault leaves exactly one `interventions.jsonl` row and one keyed bug draft (a repeat of the same fault in a second fake shift bumps the draft's `Seen:` count instead of filing a second); a fake early close with tasks held waits for one attention session before closing; with `attention: off` in the brief, or with the amendments unruled, the same shift is report-only and byte-identical to phase 4; every existing `tests/test_orchestrator_*.py` and `tests/test_physiology_reflexes.py` suite passes unchanged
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

1. A third session kind, `spawn_attention`, beside `spawn_closeout`, with its own template
   (`attention_template.md`: read the Autonomic log first, diagnose, act only through the slot
   command file and the allowlist, write the intervention row, end), its own name
   (`autonomic:<key>`), `_measure(kind="attention")`, and a watcher-side time cap and token cap
   enforced with `claude_stop`.
2. A slot command file the attention session writes; the tick applies it through
   `_apply_command(who="autonomic")`, filtered to the allowed commands. No GitHub comment.
3. Repairs as ops the tick applies, each reversible and each recorded: drop a branchless
   non-`filed` claim row (Mind writer), release a stale lease (slot marker), refetch the
   Mind origin (Mind writer fetch, inside the existing cadence cap), add a brief exclude
   (a `counters["excluded"]` overlay in `_brief.effective`; the brief file is not edited),
   re-kick the watcher.
4. Keyed bug drafts through the one Mind writer: a create-or-bump op that files
   `draft/bug/pyautobrain/autonomic_<key>.md` with `Source-key:` and bumps `Seen:` on a repeat.
5. The look before an early close: when early-close-held fires and no attention session
   has run for it, start one and hold `close_early` until it ends or hits its time cap.

## Boundaries

- The tick stays deterministic: it computes reflexes, applies queued ops and commands,
  and starts sessions. Judgment lives in the attention session and `_attention.py`.
- The never-list in AUTONOMY.md stands whole: no merge beyond the tiers, no Heart ack,
  no force flag, no raised totals, no dotfiles, no other campaign's RAL jobs, no organ fix
  merged mid-shift.
- Attention sessions make no GitHub write: no comment, label, PR or review.
- Not in scope: mid-shift organ fix PRs, the multi-process brief and `/shift` (phase 6),
  widening to merges (phase 7).
