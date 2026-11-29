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
