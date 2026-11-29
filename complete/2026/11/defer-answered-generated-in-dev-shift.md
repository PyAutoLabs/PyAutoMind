## Outcome (2026-11-29, merged by human /prm)

- Status: complete (merged)
- PR: https://github.com/PyAutoLabs/PyAutoBrain/pull/763 (merge b3880297779ca6f973ae783802c90b13e3449bb4)
- Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/762 (closed)
- Found: before the fix, an answered generated prompt a dev shift turned down was skipped, not consumed. An earlier-shift park stayed in `planned["resume"]`, so the digest wrongly listed it as released. The dev shift's own park sat in `inshift_pending` every tick, never spawned, and held its library all shift.
- Fixed: both turn-down reasons move a resumed task to `deferred` (answer kept, pending entry cleared), with `waits_for` "ordinary" (#741) or "maintenance" (#761's dev-shift rule); `released_here()` defers a dev shift's own generated park; `pick_record()` stores `source_key`; the digest says which shift resumes it.
- Human ruling 2026-11-29 ("Maintenance takes generated"): generated drafts are a maintenance shift's own work, so `takes_answered_restart()` lets a maintenance brief resume an answered generated prompt it did not name. This ends a dev → maintenance → ordinary bounce. Non-generated answered tasks keep the 2026-11-28 rule (#741).
- Tests: new `tests/test_dev_brief_answered_generated_deferred.py` (3 of 5 red on the old code, written first); #761's resumed-generated test updated to the new rule; #741 tests unchanged. Suite 2930 passed; CI 2/2 green; Heart dev-ship pass.

## Original prompt

# A dev shift defers an answered generated prompt to the next maintenance shift

Type: bug
Target: PyAutoBrain
Repos:
- PyAutoBrain
Difficulty: small
Autonomy: supervised
Priority: normal
Status: active
Filed: 2026-11-29
Issued: 2026-11-29
Epic: autonomous-orchestrators
Consequence: glance
Witness: a test where a dev brief meets an answered generated park it did not name: the task is not resumed, it is listed in `deferred` with the answer kept and "next maintenance shift" in the digest, and a following maintenance brief resumes it; the #741 maintenance-shift deferral test still passes
Review-minutes: 3
Lane: any
Unattended: ready

Known limit from PyAutoBrain#757/#761 (record `complete/2026/11/retire-gate-open-574.md`): a dev shift that rejects a resumed generated prompt (`DEV_SHIFT_GENERATED_REASON`) does not move its answer to `deferred`, as the watcher does for a maintenance shift's `ANSWERED_RESTART_REASON` rejection (`_orchestrator.py` ~2605). The human asked on 2026-11-29 to file and fix it now. Plan in PyAutoBrain#762.
