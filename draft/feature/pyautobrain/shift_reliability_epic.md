# Shift reliability — shifts that don't go idle, don't drift, and don't need rescuing

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
- PyAutoMind
- PyAutoHeart
- PyAutoHands
Themes:
- mind-workflow
- ci-smoke
- release
Difficulty: too-large
Autonomy: human-required
Priority: high
Status: campaign map — phases route through /start_dev one at a time; this file is never issued itself and nothing here is bulk-issued
Consequence: judge
Witness: phase 1 — a replay of the 2026-12-06-pm brief (two branchless `status: filed` rows, queue #1 judge-tier, wsl-data epics on the laptop) under `pyauto-brain batch brief --check` reports no repo held by a branchless row, gives every queue.md entry a fate line, and includes `wsl-data`; phase 2 — the watcher picks up a brief pushed to origin/main while the shared Mind checkout is dirty and behind; phase 3 — a shift workspace PR passes `navigator / Catalogue staleness` first time; phase 4 — Heart is GREEN at launch with no human heart-ack while release Colab-bump PRs exist
Review-minutes: 30
Unattended: needs-slicing
Lane: local-dev
Epic: shift-reliability
Filed: 2026-12-06

## Why

Shift 2026-12-06-pm (PyAutoMind#619, record `batches/2026-12-06-pm.md`) closed
early, held most of the libraries on ghost claims, skipped the human's top
queue entry and needed the human to step in several times. The human approved
this epic in chat on 2026-12-06 ("file as epic and then do them in auto mode").
The incidents, numbered as the phase prompts cite them:

1. The watcher ignored a pushed brief: the shared Mind checkout was 16 commits
   behind, held back by a stale uncommitted `active.md` edit, and the
   orchestrator reads the brief from the working tree.
2. A /prm close-out worker set `PYAUTO_WT_FORCE=1` to get past
   `worktree_remove`'s stale-claim guard, because the shared checkout lagged
   origin. That flag is forbidden.
3. Two `status: filed` active.md rows with no worktree, branch or PR
   (interferometer-dirty-map-noise, ep-scaling-community-48) held PyAutoFit,
   PyAutoArray, PyAutoGalaxy and PyAutoLens: 4 planned tasks blocked, and the
   digest showed 216 backlog drafts skipped. Holds come from
   `agents/conductors/batch/_claims.py` `claim_sections` / `_not_a_claim` and
   `_orchestrator.py` `_held_for`; the `(no branch …)` marker (PyAutoBrain#742)
   was the manual unblock.
4. queue.md #1 (`draft/bug/autofit/blas_thread_oversubscription_multiprocess_searches.md`,
   judge tier) was rejected as "outside the brief's scoped backlog": `brief --new`
   scopes the dip to `tiers: notify, glance` plus queued epics.
5. Queued epics #10/#11 were skipped because their phases are `Lane: wsl-data`
   and `brief --new` defaults lanes to `any local-dev ral`, even on the laptop.
6. The shift closed early at 12:42Z (`early_close_ready`) while tasks were
   held. After the holds were released it could not reopen, and `/add` after
   close is ignored. A follow-up shift was blocked three ways: `brief --new`
   refuses slot `2026-12-06-pm2`; a closed-early brief still counts as open for
   the "two open briefs" rule (`find_briefs`); and the review-minutes-actual gate.
7. Shift PRs autolens_workspace#729 and #730 failed CI `navigator / Catalogue
   staleness`: workers added scripts without rerunning PyAutoHands
   `autohands/regenerate_navigator.py autolens` (regenerates `llms-full.txt` +
   `workspace_index.json`), and sibling PRs then collide on those generated files.
8. results_library_p5c (Q49) parked because shift workers got "ssh refused" to
   RAL (`euclid_jump`), although the human's laptop has access. Hypothesis
   (unverified): `worker_env` in `_orchestrator.py` lacks the SSH agent/config.
   Nothing checked RAL reachability at launch.
9. Heart stayed RED/YELLOW across launches, needing a human heart-ack twice:
   7 open release `Colab URL bump` PRs per library (PyAutoFit#1804–#1819, the
   same on PyAutoGalaxy/PyAutoLens, oldest 9 days) raise `open-pr`, plus the
   stale release rehearsal and push-credential reads.
10. The session drafted `expected-effects:` lines by hand; the rules say the
    human writes them, but nothing drafts them for confirmation.
11. Close-out workers decided by themselves that worktree data (simulated
    datasets, test-mode output) was regenerable before deleting it.
12. The token budget was raised to 10M but the shift closed with about 2M
    spent: nothing startable was left, and nothing forecast that at launch.

## Phases

One prompt per item, one issue per repo per phase, each through `/start_dev`
(the human asked for these to run in `--auto` mode). The Brain prompts edit the
same batch-conductor files (`_brief.py`, `_orchestrator.py`, `_claims.py`,
`_watch.py`, `bin/worktree.sh`), so they chain with `Blocked-by:` in the order
below. The PyAutoMind, PyAutoHeart and PyAutoHands prompts are independent.

1. **Shifts don't go idle (PyAutoBrain).**
   - 1a branchless rows hold nothing — one shared rule in `_claims.py` for the
     planner, watcher, `brief --check` and `batch ready` (incident 3).
     Mind half: `create_issue` writes filed rows with the no-branch marker.
   - 1b queue coverage — `brief --new` includes queued standalone prompts;
     `brief --check` prints every queue.md entry's fate and a startable-work
     forecast against the token budget (incidents 4, 12).
   - 1c lanes — `brief --new` includes every lane the host has (incident 5).
   - 1d resume — reopen a closed-early brief before review-at; closed-early
     briefs leave `find_briefs`; `-pm2` slots accepted; rule on the
     review-minutes-actual gate (incident 6).
2. **Shared-checkout drift.** Brain: watcher reads brief/active.md from
   `origin/main`; `worktree.sh` claim check reads a fetched `origin/main`; a
   PreToolUse hook blocks `PYAUTO_WT_FORCE=1` (incidents 1, 2). Heart: a
   report-only "shared Mind checkout dirty with a change already on origin/main"
   check.
3. **Worker quality gates (PyAutoBrain).**
   - 3a navigator regeneration in ship_workspace / the worker pre-PR gate and
     after sibling merges (incident 7; a PyAutoHands prompt only if the
     generator itself needs changes).
   - 3b worker SSH to RAL plus a BatchMode reachability check in
     `brief --check` (incident 8).
4. **Heart noise and launch friction.** Hands/Heart: release Colab-bump PRs
   stop raising `open-pr` (incident 9). Brain: `brief --new` drafts
   `expected-effects:` for confirmation; `worktree_remove` gets an explicit
   regenerable-data allowlist (incidents 10, 11).

## Boundaries

- Filing only on 2026-12-06; no code written with this ledger.
- No prompt edits `~/.claude` or any dotfile: installing the hook is the
  human's step.
- `PYAUTO_WT_FORCE=1` stays forbidden; phase 2 enforces that, it does not relax it.
- Phase 1d keeps the review-minutes-actual gate unless the ledger docs justify
  an exception, recorded in the PR.
- Merge and close stay human.

## Members

- Phase 1a: `draft/feature/pyautobrain/shift_reliability_p1a_branchless_rows_hold_nothing.md`;
  `draft/feature/pyautomind/shift_reliability_p1a_filed_rows_no_branch_marker.md`
- Phase 1b: `draft/feature/pyautobrain/shift_reliability_p1b_queue_coverage_and_forecast.md`
- Phase 1c: `draft/feature/pyautobrain/shift_reliability_p1c_host_lanes.md`
- Phase 1d: `draft/feature/pyautobrain/shift_reliability_p1d_reopen_closed_early_brief.md`
- Phase 2: `draft/feature/pyautobrain/shift_reliability_p2_watcher_reads_origin_main.md`;
  `draft/feature/pyautoheart/shift_reliability_p2_dirty_mind_checkout_check.md`
- Phase 3a: `draft/feature/pyautobrain/shift_reliability_p3a_navigator_regeneration.md`
- Phase 3b: `draft/feature/pyautobrain/shift_reliability_p3b_worker_ral_ssh.md`
- Phase 4: `draft/feature/pyautohands/shift_reliability_p4_release_colab_bump_prs.md`;
  `draft/feature/pyautobrain/shift_reliability_p4_expected_effects_and_regenerable_data.md`

## Log

- 2026-12-06 — filed from shift 2026-12-06-pm's incidents (PyAutoMind#619);
  human approved filing as an epic and running the phases in auto mode.
  Queued at the top of queue.md.
