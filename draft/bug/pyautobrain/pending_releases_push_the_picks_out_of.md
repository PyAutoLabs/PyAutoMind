# Pending releases push every suggested task out of the cockpit feed

Type: bug
Target: PyAutoBrain
Repos:
- PyAutoBrain
Themes:
- dashboard
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: `state.json` rendered from a Mind with 47 pending-release PRs still has rows for suggested tasks, and every task which waits on the human.
Review-minutes: 3
Unattended: ready
Lane: any
Filed: 2026-12-29

The feed keeps 20 items (`STATE_ITEM_CAP` in `agents/conductors/intake/_intake.py`). With 47 PRs waiting for a release, 8 pending-release rows fill what the tasks in progress leave, and none of the suggested tasks appear.

Suggested: one row per library with the number of PRs, or a limit per kind of row.

Source: cloud Growth shift of 2026-12-29.
