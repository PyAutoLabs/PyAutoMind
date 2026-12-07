Shift reliability phase 3c: shift workers get keychain's ssh agent socket; the RAL probe tests the worker env. Merged 2026-12-07 as PyAutoBrain#814 (73e4e84923) via human /prm after a GREEN ci-verdict; issue PyAutoBrain#811 closed.

What shipped:
- `agents/conductors/batch/_ssh_agent.py` (new): resolves the live agent socket named by keychain's `~/.keychain/<host>-sh` file; a stale or non-socket path is omitted.
- `_orchestrator.py`: `shift_env` / `worker_env` carry that socket as `SSH_AUTH_SOCK`, so watcher-started workers and daemon spares can reach the agent holding the passphrase-protected key.
- `_ral.py`: the RAL probe runs ssh with the worker's environment (dropping the caller's `SSH_AUTH_SOCK` when keychain names no live socket) and its detail says keychain has not been unlocked since boot.
- `agents/conductors/batch/AGENTS.md` updated; tests `tests/test_ssh_agent_socket.py`, `tests/test_shift_env_settings.py`.

Gates at PR-open: `pytest tests/ -q` 3390 passed, 1 skipped; CI green. The PR description was mistakenly carried over from #813 (it says "Closes #810"); the commit and files are this task's, and #811 was closed by the commit.

Remaining (not code in this task):
- Human, option 4: add `BatchMode yes`, `KbdInteractiveAuthentication no`, `PasswordAuthentication no` to the `jump_finan` Host block of `~/.ssh/config`.
- Boot limit: workers fail until an interactive terminal unlocks keychain after boot; the probe now warns about it.
- A real watcher-started worker transcript reaching RAL is still to be captured at the next shift that grants `ral`. PyAutoBrain#798 stays open for the human.

## Original prompt

# Shift reliability 3c: shift workers get keychain's ssh agent socket; the RAL probe tests the worker env

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
Themes:
- mind-workflow
Difficulty: small
Autonomy: supervised
Priority: normal
Status: draft
Consequence: judge
Witness: `pytest tests/` in PyAutoBrain with new cases — a real unix socket bound in tmp_path, named by a fixture `~/.keychain/<host>-sh` file, is returned by the helper and carried as `SSH_AUTH_SOCK` by `shift_env` and `worker_env`; a stale or non-socket path is omitted; `_ral.probe` runs ssh with an env that drops the caller's `SSH_AUTH_SOCK` when keychain names no live socket, and its detail then says keychain has not been unlocked since boot
Review-minutes: 10
Unattended: never
Lane: local-dev
Filed: 2026-12-07
Issued: 2026-12-07
Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/811
Epic: shift-reliability
Phase: 3c

Source: ruling R7 (epic ledger `draft/feature/pyautobrain/shift_reliability_epic.md`, Rulings) on the phase 3b diagnosis, PyAutoBrain#798. The human approved this plan in chat on 2026-12-07 ("Yes, all three"). Runs from a chat session, not a shift: PyAutoBrain is an organ a shift never edits.

## Background

Watcher-started shift workers (and the daemon spares that host them) run with
no `SSH_AUTH_SOCK`, so ssh cannot reach the agent holding the
passphrase-protected key and the RAL jump hop fails with "Too many
authentication failures". The human's agent comes from `keychain` in the
interactive `.bashrc`; its socket path changes each boot, and
`~/.keychain/<hostname>-sh` holds `SSH_AUTH_SOCK=...; export SSH_AUTH_SOCK;`.
The launch probe passed because it runs in the chat session, which has the
socket. Full diagnosis: PyAutoBrain#798.

## What to do (R7 options 1 + 5)

1. A small helper (`agents/conductors/batch/_ssh_agent.py`):
   `agent_sock(base_env, home, hostname)` returns the keychain file's
   `SSH_AUTH_SOCK` when that path exists and is a socket (`S_ISSOCK`); else
   the base env's `SSH_AUTH_SOCK` when it is a live socket; else None. Parse
   strictly; never raise.
2. `_orchestrator.shift_env` adds `SSH_AUTH_SOCK` when found, computed per
   call (so per tick and spawn). It is a path, not a secret; the docstring
   says so. `worker_env` sets or overrides it likewise.
3. `_ral.probe` runs ssh with the env a worker would get: `os.environ` minus
   `SSH_AUTH_SOCK`, plus the helper's result. With no socket found the detail
   says keychain has not been unlocked since boot. It stays a warning (R3 and
   the 2026-11-22 ruling).
4. Tests as in the Witness; synthetic names in fixtures.
5. Docs: the batch `AGENTS.md` notes that workers get the keychain agent
   socket, the boot limit (workers fail until an interactive terminal unlocks
   keychain after boot), and the human's own option-4 step.

## Boundaries

- Option 4 is the human's act: add `BatchMode yes`,
  `KbdInteractiveAuthentication no` and `PasswordAuthentication no` to the
  `jump_finan` Host block in `~/.ssh/config`. Agents never edit SSH config,
  dotfiles, keychain setup or credentials, and never print key material.
- No passphrase-less key (option 6 rejected).
- Does not touch `bin/worktree.sh`, `skills/prm`, `skills/community` or
  `skills/start_dev_for_user` (sibling tasks own them).
- Merge and close stay human (/prm).
