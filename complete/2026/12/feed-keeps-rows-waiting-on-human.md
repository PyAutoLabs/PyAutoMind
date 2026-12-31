# The cockpit feed keeps every row which waits on the human

Shipped 2026-12-31, merged on the human's `/prm`. From the cloud shift 2026-12-30-pm; reviewed independently until no blockers remained. PyAutoLabs/PyAutoBrain#984. No issue.

One row per library for pending releases was already on main. What was left: `state.json` kept its first 20 rows whatever they said, so 24 waiting tasks dropped four of them and every suggested task. The limit now cuts only info rows, and at least three suggested tasks are listed (`STATE_PICK_FLOOR`; the human kept 3 on 2026-12-31).

**Not checked:** how the phone or cockpit shows a feed of more than 20 rows.

## Original prompt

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
