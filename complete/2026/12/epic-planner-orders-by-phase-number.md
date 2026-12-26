- completed: 2026-12-26
- organ-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/971
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/667

PyAutoBrain#971, merged on 2026-12-26 on the human's word in chat.

- **What changed:** a phase whose `Blocked-by:` names an open, later phase of its own epic is passed over when the next phase is chosen. The phase itself is still refused as blocked.
- **Checked:** 9 new cases. On the Mind of 2026-12-26 every next phase and every refusal reason is the same before and after.
- **Decisions taken:** a phase blocked by a release, an earlier phase or another epic still holds later phases back. A phase that waits for a later one is passed over for every later phase, not only its blocker, because two phases could otherwise deadlock.

## Original prompt

# The epic planner orders phases by number, so a lower-numbered phase that depends on a higher one sorts first

Type: bug
Target: PyAutoBrain
Repos:
- PyAutoBrain
Difficulty: small
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-12-20
Epic: autonomous-orchestrators
Consequence: judge

## Why

Found by the independent review of the merged phase 15 work (gpt-6.3-astra, 2026-12-20, finding 12;
Pulse/Insight/Mind fixes in PyAutoLabs/PyAutoPulse#109). In `agents/conductors/batch/_batch.py`,
`next_phases` takes each epic's lowest unshipped `Phase:` number and `pool_gate` refuses every
higher phase as "not next". The autonomous-orchestrators epic now builds phase 5 (shared RAL
packets, `complete/2026/12/ral-packets-shared-gateway.md`, shipped 2026-12-20) *after* phase 15c and 15d,
and phase 15e after phase 5. By number, phase 5 is "next" while its own prerequisite, 15d
(PyAutoLabs/PyAutoBrain#871), is phase 15, so the planner's order and the real build order disagree.
The dependency is already recorded in planner-readable form as `Blocked-by:` headers on the phase 5
and 15e drafts.

## What to build

Let a task's `Blocked-by:` (an issue or prompt path that is not yet done) take precedence over phase
number inside one epic: a phase whose `Blocked-by:` names an unshipped task is not startable, and it
does not hold back phases its blocker belongs to. Keep plain numeric order for epics without
cross-phase `Blocked-by:`. Tests: the phase 5 / 15d / 15e case above, and an epic with plain numeric
phases unchanged.

Until it ships, start phase 5 and 15e by hand.
