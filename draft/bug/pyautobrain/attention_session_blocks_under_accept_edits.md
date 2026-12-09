# Autonomic attention sessions cannot act under a `worker-mode: acceptEdits` brief

Type: bug
Target: PyAutoBrain
Repos:
- PyAutoBrain
Themes:
- autonomy
- orchestration
Difficulty: small
Autonomy: human-required
Priority: medium
Filed: 2026-12-09
Epic: physiology-life
Consequence: judge
Lane: local-dev

## What happened

The live attention check (PyAutoBrain#837, run 1, 2026-12-09 10:25–11:01Z) ran with
`worker-mode: acceptEdits`. An attention session launches with the brief's worker
mode (`RealSpawner.spawn_attention` → `--permission-mode <worker-mode>`), so each
session's read-only diagnosis Bash calls (`git status`, reading slot files) waited on a
permission prompt nobody answers. Both sessions were stopped at the 20-minute cap
having done nothing. Under `auto` (the default, run 2) the same faults were handled in
about a minute each.

`acceptEdits` is an allowed brief value (`_brief.WORKER_MODES`), so a shift that sets it
silently has no working Autonomic.

## Options to decide

1. Attention sessions run in their own fixed mode (e.g. always `auto`), independent of
   `worker-mode:`, with `ATTENTION_DENY` still applied.
2. Keep inheriting, but add an allow-list of read-only commands to the attention
   `--settings`.
3. Refuse (or warn at launch) a brief with `attention: on` and `worker-mode: acceptEdits`.

Evidence: `Science/scratch/physiology_attention_live_check/` (README, run 1 section).
