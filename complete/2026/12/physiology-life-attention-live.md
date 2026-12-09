- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/837
- completed: 2026-12-09
- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/838
- epic: physiology-life, live attention check before phase 6 (ledger `draft/feature/pyautobrain/physiology_life_epic.md`)
- tier: judge (declared), merged on the human's /prm; Brain 0614c75. CI GREEN 2/2 on bea1540
- summary: |
    The first live check of Autonomic (master orchestrator)'s attention. `PYAUTO_ORCHESTRATOR_FAKE=attention` keeps stub workers but starts real `claude --bg` attention sessions (`FakeWorkersLiveAttention`, the `RealSpawner.spawn_attention` route; no merges, PR reads or shift-end sweep). `bin/attention_live_check.py` runs a shift with three injected faults over an isolated throwaway Mind (a local bare repo as origin; `PYAUTO_ROOT`, `PYAUTO_ORCHESTRATOR_HOME`, `XDG_STATE_HOME` inside it) and writes a verdict and evidence.
- witness: |
    Live PASS, `--worker-mode auto`, 2026-12-09 11:05-11:17Z: idle-with-room -> drop-branchless-claim + rekick-watcher; worker-blocked -> release-stale-lease; mind-checkout -> no action (left for the human). One interventions row and one autonomic_* draft each; each session reported and ended in about 1 min (38-45k tokens); 15 deny rules and blanked env on every launch; no gh/push/fetch call, nothing denied (so no deny rule was exercised live); real PyAutoMind main unchanged. Run 1 (`acceptEdits`) was PARTIAL: sessions blocked on permission prompts.
- gates: full suite 3685 passed, 1 skipped; Heart dev-ship gate GREEN for PyAutoBrain (2026-12-09 11:41Z). First CI run RED on the tenant firewall (hardcoded PyAutoMind URL in the harness), fixed in bea1540.
- decisions:
    - A `status: filed` branchless row holds nothing by design; the claim fault uses a non-filed branchless row.
- traps:
    - Every `PYAUTO_ORCHESTRATOR_FAKE` check must treat `attention` as a dry shift (`_default_pr_state`, `_sweep_cfg`); the sweep read real runs through gh until 3c0a7ec.
    - The tenant firewall refuses org names and URLs in unlisted organ files; read them from a checkout's origin.
    - Attention sessions inherit the brief's `worker-mode`; `acceptEdits` stalls them.
- follow-ups:
    - `draft/bug/pyautobrain/attention_session_blocks_under_accept_edits.md`
    - `draft/bug/pyautobrain/early_close_without_early_close_held_anomaly.md`
    - Epic phase 6 (multi-process brief and the `/shift` door).

## Original prompt

# Physiology and Autonomic: live attention check (fake workers, real attention sessions)

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
Themes:
- autonomy
- orchestration
Difficulty: medium
Autonomy: human-required
Priority: high
Filed: 2026-12-09
Issued: 2026-12-09
Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/837
Epic: physiology-life
Consequence: judge
Witness: a live laptop run of `attention_live_check` with fake workers and REAL `claude --bg` attention sessions over an isolated throwaway Mind: three injected faults (a branchless non-`filed` claim row holding a brief task's repo, a dirty Mind checkout, a worker reported blocked on a prompt); the shift keeps ticking; each fault leaves exactly one `interventions.jsonl` row and one `autonomic_*` bug draft on the throwaway Mind's `main`; no `autonomic:` session left running; real PyAutoMind `origin/main` unchanged before/after; each session's argv/settings recorded and its transcript shows no `gh`/push/fetch call succeeding
Review-minutes: 20
Unattended: never
Lane: local-dev

## Request (human, 2026-12-09, verbatim)

physiology-life: live attention check before phase 6. Run the epic's phase 5 witness for real: a fake shift with three injected faults (a branchless `status: filed` row, a stale Mind checkout, a worker blocked on a prompt). It keeps running, and each fault leaves one intervention row and one bug draft. It must start a real `claude --bg` attention session, so its deny settings and env are verified live (never verified so far: the 2026-12-08-pm test shift fired no reflex). Short laptop run. Epic ledger: PyAutoMind draft/feature/pyautobrain/physiology_life_epic.md.

## Why

Phase 5b shipped with its witness at unit/fake-shift level only (record
`complete/2026/12/physiology-life-p5b.md`: "Not yet verified against a live
`claude --bg`: the permission deny settings and the stripped session env").
The test shift 2026-12-08-pm (Mind#629) fired no reflex, correctly (its idle
run began at 15:33Z with 27 min left, under the 30-min set point), so no
attention session has ever run live. Phase 6 builds on attention.

## Survey corrections (2026-12-09, checked in code)

- A `status: filed` branchless row holds nothing by design
  (`_claims.filed_not_started`) and `drop-branchless-claim` refuses it
  (`_orchestrator.py` ~4967). The fault is a branchless row with any other
  status (the 12-06 shape); it feeds idle-with-room via
  `backlog_gates["origin_branchless"]`.
- Dry shifts cannot start a real session: `default_spawner` returns
  `FakeSpawner` (stub `spawn_attention`) under `PYAUTO_ORCHESTRATOR_FAKE=1`.
- Stub workers can never be blocked: `stalled_since` is set only for a
  "real" lease (an `agent_id`, no `pid`) whose agents view says `blocked`.
- mind-checkout fires on 2 bad reads (dirty or read error), reads at most
  every 5 min; behind alone never fires.

## Plan (approved by the human in chat 2026-12-09)

1. `PYAUTO_ORCHESTRATOR_FAKE=attention`: a `FakeSpawner` subclass whose
   `spawn_attention` reuses the `RealSpawner` path; selected in
   `default_spawner`. `real` stays False (no token reserve, login probe or
   park stops beyond today's dry shift; nothing merges).
2. A witness harness (`agents/physiology/attention_live_check.py` plus a thin
   `bin/` entry) that builds an isolated workspace: a bare repo as the
   throwaway Mind's origin, cloned with `ledger_merge.py` seeded (the
   `_shift_fixtures.ledger_mind` / `_witness_mind` pattern); `PYAUTO_ROOT`,
   `PYAUTO_ORCHESTRATOR_HOME`, `XDG_STATE_HOME` inside it (so
   `rekick-watcher` cannot kick the real watcher); a brief with a non-URL
   `issue:` (no gh posting), `attention-cap: 4`, `attention-tokens: 500000`,
   review-at 60 min out, worker-mode `acceptEdits`. It ticks via
   `orchestrator.tick(..., spawner=, agents=)` about every 60 s with an
   overlay agents view (fake worker's `agent_id` reported `blocked`, real
   `autonomic:` ids passed through to `claude agents`), dirties a tracked
   Mind file after tick 1, and stops at three intervention rows or 30 min,
   printing the verdict and evidence.
3. Live-setting evidence: record each session's argv and settings JSON; scan
   its transcript for denied tools and any `gh`/`git push`/`git fetch`
   attempt; `git ls-remote` the real PyAutoMind before and after.
4. Unit tests for the new spawner mode and the harness fixture with a
   scripted fake `claude` (CI never starts a session). Use organ repos as
   fixture repos (tenant firewall); read argv after `--name` (systemd-run
   scope in CI).
5. The live run on the laptop (~25–30 min, three Opus sessions, ≤500k
   attention tokens). Evidence to
   `Science/scratch/physiology_attention_live_check/`, verdict on the issue.

Tier and merge mode: judge, so the human's /prm.

## Risks

- `claude --bg` may refuse an untrusted folder: place the isolated root under
  an already trusted path if so.
- Sessions can Edit/Write (not denied); cwd and `PYAUTO_ROOT` are the
  isolated root, so writes stay there.
- A session hitting an unforeseen check is a FAIL with evidence, which is
  still the result this task exists to get.
