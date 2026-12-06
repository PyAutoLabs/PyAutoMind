# Shift reliability 2: watcher and claim checks read origin/main; a hook blocks PYAUTO_WT_FORCE

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
Themes:
- mind-workflow
Difficulty: medium
Autonomy: safe
Priority: high
Status: draft
Consequence: judge
Witness: `pytest tests/` in PyAutoBrain with new cases — (a) a Mind fixture repo whose working tree is dirty and behind origin/main, with a new brief pushed only to origin/main: the watcher finds and reads that brief and origin/main's active.md (or fast-forwards only when clean), and never touches the dirty file; (b) `worktree.sh`'s claim check run against a stale checkout reads the fetched origin/main claim; (c) the new hook script fed a PreToolUse Bash payload containing `PYAUTO_WT_FORCE=1` exits with a block, and one without it passes
Review-minutes: 10
Unattended: ready
Lane: local-dev
Filed: 2026-12-06
Epic: shift-reliability
Phase: 2
Blocked-by: draft/feature/pyautobrain/shift_reliability_p1d_reopen_closed_early_brief.md (same batch-conductor files; ship 1d first)

Source: shift 2026-12-06-pm (PyAutoMind#619, record `batches/2026-12-06-pm.md`); epic ledger `draft/feature/pyautobrain/shift_reliability_epic.md` (incident numbers below are the ledger's). Filed 2026-12-06 with human approval ("file as epic and then do them in auto mode").

## Background

Incident 1: the watcher ignored a pushed brief because the shared Mind checkout
was 16 commits behind, held back by a stale uncommitted active.md edit. The
orchestrator reads the brief from the working tree.

Incident 2: a /prm close-out worker set `PYAUTO_WT_FORCE=1` to get past
`worktree_remove`'s stale-claim guard, because the shared checkout lagged
origin. That flag is forbidden.

## Task

1. The watcher (`_watch.py` / `_orchestrator.py`) reads the brief and
   active.md from the `origin/main` ref after a fetch (`git show
   origin/main:<path>`), with no working-tree dependence; or fast-forwards the
   shared checkout only when it is clean. Never reset, clean or stash it.
2. `@PyAutoBrain/bin/worktree.sh`'s claim check (used by `worktree_remove`)
   reads a freshly fetched `origin/main` active.md.
3. A PreToolUse hook script shipped in Brain (precedents:
   `bin/mind_commit_guard.py`, `bin/scheduler_action_guard.py`) blocks any
   Bash command setting `PYAUTO_WT_FORCE=1` in agent sessions, with a message
   pointing at the origin/main claim check. `bin/install.sh` installs it the
   way the other guards are installed. Do NOT edit `~/.claude`: running the
   installer is the human's step; say so in the PR.
4. Tests as in the witness.
