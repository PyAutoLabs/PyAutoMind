# Physiology-life follow-up: `/cap <key> <n> <process>` lowers one process's ceiling

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
Themes:
- autonomy
- orchestration
Difficulty: small
Autonomy: human-required
Priority: low
Filed: 2026-12-09
Epic: physiology-life
Consequence: judge
Lane: local-dev
Unattended: never

## Request (human, 2026-12-09)

Deferred from phase 6b and again at 6c plan approval (PyAutoBrain#843): a steering command
`/cap <key> <n> <process>` on the shift issue that lowers one process's ceiling for
tokens, sessions or merges, never above its share-derived ceiling and never raising a
shift total (ruling 1). Today `/cap` (`_cmd_cap`, `CAP_KEYS` in
`agents/conductors/batch/_orchestrator.py`) lowers only shift-wide caps; per-process
ceilings come from `agents/physiology/_allocate.py` (`ceilings`, `effective`).

## Witness (to settle at planning)

In the 6b two-process fake harness, `/cap sessions 2 growth` lowers Growth's session
ceiling to 2, its next spawn past 2 is refused with a reason naming the cap, and the
allocator never moves budget above the lowered ceiling.
