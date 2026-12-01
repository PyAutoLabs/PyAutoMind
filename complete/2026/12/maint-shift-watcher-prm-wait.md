## maint-shift-watcher-prm-wait
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/790
- completed: 2026-12-01
- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/793
- summary: Shipped as item 2 of maint-shift-rough-edges (commit 764be41). A named task held only by another task's claim whose PRs all read HEALTHY counts as startable, so the shift does not close early. The status comment says "waiting on your /prm of <repo>#<n> to start <task>". A claim with no PR, or with a red, pending or merged PR, is still final.
- decision: the human approved on 2026-12-01 an amendment to AUTONOMY.md's "watcher's network surface" (60fe57b): gh pr checks on another claim's PRs, and a Mind refetch on the parked-question cadence while a /prm wait is open.
- see: complete/2026/12/maint-shift-rough-edges.md

## Original prompt

# Watcher closes a shift early while a named task waits only on a claim held by a green PR

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
Difficulty: small
Autonomy: safe
Priority: normal
Status: formalised
Issued: 2026-12-01
Consequence: judge
Witness: A watcher replay with one named task blocked by a green awaiting-merge claim keeps the shift open and names the PR in the status comment. Releasing the claim starts the task on the next tick. Tests fail on base.
Review-minutes: 9
Unattended: never
Lane: local-dev

## What happened

Shift 2026-11-30-pm (PyAutoMind#617) closed early at 18:21Z, with review-at at 20:00Z ("nothing was left to run, start or judge"). One named task had not started. Its repo was claimed by a task whose PR (autolens_workspace#726) was CI-green and waiting only for the human's `/prm`. The human ran `/prm` at about 18:24Z, three minutes after the close, so the task never ran.

## What it should do

When every remaining named task is blocked only by a repo claim whose PR is green and awaiting `/prm`, do not close early. Keep the slot open until review-at. Have the status comment name the PR to `/prm` ("waiting on your /prm of autolens_workspace#726 to start …"), and start the task on the first tick after the claim is released. A claim held by a red, pending or no-PR task still counts as "nothing left to run".

<!-- formalised by the Intake (Conception) Agent on 2026-11-30 from file:/tmp/claude-1000/-home-jammy-Code-PyAutoLabs/c5a0a3ac-2339-45ec-9b8d-7385056160ab/scratchpad/intake5/2_watcher_waits_on_prm_claim.md -->
