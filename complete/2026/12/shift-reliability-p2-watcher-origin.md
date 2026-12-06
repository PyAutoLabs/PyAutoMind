Shift reliability phase 2, Brain half. Merged 2026-12-06 as PyAutoBrain#806 (2f14231987) via human /prm; issue PyAutoBrain#805 closed.

What shipped:
- The shift tick reads the brief from origin/main with `git show origin/main:` and copies it into the slot under the same file name, so workers and `_worktree_release_queued` see a stable `PYAUTO_SHIFT_BRIEF` path. No fetch, no fast-forward, no write to the shared Mind checkout's working tree or index.
- `worktree.sh` refuses `PYAUTO_WT_FORCE=1` when `PYAUTO_SHIFT_WORKER=1`, naming the human-only allowance; without the marker today's behaviour is kept. The dirty-tree and stale-claim messages no longer tell an agent to set the flag.

Gates at PR-open: tests 3365 passed, smoke ok, independent review FINDINGS then re-review CLEAN after one fix, Heart dev GREEN.

With the Heart half (PyAutoHeart#396, `complete/2026/12/shift-reliability-p2-mind-checkout-check.md`) phase 2 is COMPLETE. Follow-up: the force-flag ban covers only shift workers; chat-launched agent sessions (the actual 2026-12-06 incident was a /prm close-out sub-agent) are filed as `draft/feature/pyautobrain/shift_reliability_p2b_force_flag_chat_agents.md`. NEXT in the Brain chain: 3a.

## Original prompt

# Shift reliability 2: the tick reads the brief from origin/main; worktree.sh refuses PYAUTO_WT_FORCE in agent sessions

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
Themes:
- mind-workflow
Difficulty: medium
Autonomy: safe
Priority: high
Status: active
Consequence: judge
Witness: `pytest tests/` in PyAutoBrain with new cases — (a) a Mind fixture repo whose working tree is dirty and behind its local origin/main ref, with a brief present only on origin/main: the tick reads that brief via `git show origin/main:`, copies it into the slot under the same file name, workers and `_worktree_release_queued` see a stable `PYAUTO_SHIFT_BRIEF` path, and the test asserts no `git fetch`, no fast-forward and no write to the fixture's working tree or index; (b) `worktree.sh` with `PYAUTO_WT_FORCE=1` and `PYAUTO_SHIFT_WORKER=1` refuses with a message naming the human-only allowance, and with `PYAUTO_WT_FORCE=1` alone keeps today's behaviour; (c) worktree.sh's dirty-tree and stale-claim messages no longer tell an agent to set the flag
Review-minutes: 10
Unattended: ready
Lane: local-dev
Filed: 2026-12-06
Issued: 2026-12-06
Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/805
Epic: shift-reliability
Phase: 2
Unblocked 2026-12-06: its gate, phase 1d, MERGED as PyAutoBrain#804 (record `complete/2026/12/shift-reliability-p1d-fresh-brief.md`).

Source: shift 2026-12-06-pm (PyAutoMind#619, record `batches/2026-12-06-pm.md`); epic ledger `draft/feature/pyautobrain/shift_reliability_epic.md` (incident numbers below are the ledger's). Filed 2026-12-06 with human approval ("file as epic and then do them in auto mode"); revised 2026-12-06 after adversarial review and the human's rulings R1–R4 (recorded in the ledger). Runs via `--auto` `/start_dev` from a chat session, not via a shift: PyAutoBrain is an organ a shift never edits (`self_organ_why`).

## Background

Incident 1: the watcher ignored a pushed brief because the shared Mind checkout
was 16 commits behind, held back by a stale uncommitted active.md edit.

What already reads origin/main (do not redo it): brief discovery reads the
local origin/main ref with no fetch (`_orchestrator.py` ~5391), and claims
come from origin/main (`origin_claims` ~1913). Only the tick reads the brief
from the working tree.

Incident 2: a /prm close-out worker set `PYAUTO_WT_FORCE=1` to get past
`worktree_remove`'s stale-claim guard, because the shared checkout lagged
origin. That flag is forbidden to agents. worktree.sh's own messages (~414,
~428) tell the reader to set it; `skills/prm/reference.md` ~454 keeps an
abandoned/unmerged-work allowance, which stays human-only.

## Task

1. The tick (`_watch.py` / `_orchestrator.py`) reads the brief with
   `git show origin/main:<path>` from the local ref. No new fetch, no
   fast-forward, no reset/clean/stash and no write of any kind to the shared
   checkout. Copy the brief into the slot under the same file name, so
   workers and `_worktree_release_queued` keep a stable
   `PYAUTO_SHIFT_BRIEF` path.
2. Enforce the flag ban inside `@PyAutoBrain/bin/worktree.sh`: refuse
   `PYAUTO_WT_FORCE=1` when `PYAUTO_SHIFT_WORKER=1` (set by `worker_env`
   and the close-out env, `_orchestrator.py` ~554/~588) or another
   agent-session marker the code already sets; check which markers exist and
   use only those. Reword the messages at ~414 and ~428 so they no longer
   tell agents to set the flag; reconcile `skills/prm/reference.md` ~454
   (the abandoned-work allowance stays human-only).
3. No hook, no `settings.json` and no `install.sh` hook wiring. Nothing
   outside the repo is edited.
4. Tests as in the witness.
