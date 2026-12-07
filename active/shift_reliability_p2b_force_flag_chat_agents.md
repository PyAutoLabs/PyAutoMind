# Shift reliability 2b: the PYAUTO_WT_FORCE ban also covers agent sessions launched from a human chat

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
Themes:
- mind-workflow
Difficulty: small
Autonomy: human-required
Priority: normal
Status: draft
Consequence: judge
Gate: human chooses the marker mechanism; any ~/.claude change is the human's act
Gate-cleared: 2026-12-07 — R6 "Both markers" (epic ledger)
Witness: `pytest tests/` in PyAutoBrain with new cases — `worktree.sh` with `PYAUTO_WT_FORCE=1` and the chosen agent-session marker (and no `PYAUTO_SHIFT_WORKER`) refuses with the human-only message; with `PYAUTO_WT_FORCE=1` and neither marker (the human's own terminal) it keeps today's behaviour; the existing `PYAUTO_SHIFT_WORKER=1` refusal still passes; plus a recorded manual check that a sub-agent launched from a chat session on the laptop sees the marker and a plain human terminal does not
Review-minutes: 5
Unattended: never
Lane: local-dev
Filed: 2026-12-06
Epic: shift-reliability
Phase: 2b
Issued: 2026-12-07

Source: /prm close-out of PyAutoBrain#806 (shift-reliability phase 2, record `complete/2026/12/shift-reliability-p2-watcher-origin.md`); epic ledger `draft/feature/pyautobrain/shift_reliability_epic.md`. Filed 2026-12-06 by the close-out worker at the human's request ("Prm and continue"). Runs via `/start_dev` from a chat session after the human has ruled on the Gate, not via a shift: PyAutoBrain is an organ a shift never edits (`self_organ_why`).

## Background

PyAutoBrain#806 made `bin/worktree.sh` refuse `PYAUTO_WT_FORCE=1`, but only
when `PYAUTO_SHIFT_WORKER=1` is set. That marker is set by the shift
watcher's worker and close-out environments only.

The actual 2026-12-06 incident (incident 2 in the ledger) was a /prm
close-out sub-agent launched from a human chat session. That agent carries
no `PYAUTO_SHIFT_WORKER` marker, so #806's ban would not have stopped it.
The human's own terminal must keep the override: it is the human's tool for
abandoned or unmerged work (`skills/prm/reference.md`).

## Task

1. Decide, with the human, how an agent session launched from chat is told
   apart from the human's own shell. Options to present:
   - An env marker (for example `PYAUTO_AGENT_SESSION=1`) set for every
     Claude Code / Codex session through Claude Code settings `env` or a
     `SessionStart` hook. The human installs it; agents never edit
     `~/.claude`. Brain can ship the snippet and an install note.
   - Detecting a non-interactive invocation inside `worktree.sh` (no TTY on
     stdin/stdout, or an agent-specific env var the harness already sets,
     such as `CLAUDECODE`). Check which variables are actually present in a
     chat session, a sub-agent and a human terminal before relying on any.
   - Both: refuse on either marker.
2. Implement the chosen check in `bin/worktree.sh` beside the existing
   `PYAUTO_SHIFT_WORKER` refusal, with the same human-only message.
3. Add the tests in the Witness. Test fixtures use synthetic repo names.
4. Update `skills/prm/reference.md` so it names the new marker.

## Boundaries

- Never edit `~/.claude` or any dotfile; if the chosen mechanism needs a
  settings or hook change, ship the snippet and leave installing it to the
  human.
- Do not block the human's own interactive terminal use of
  `PYAUTO_WT_FORCE=1`.
- Do not change the existing `PYAUTO_SHIFT_WORKER` behaviour.
