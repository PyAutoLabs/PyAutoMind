# Heart incidents: first-pass diagnosis in code

Type: feature
Target: pyautobrain
Repos:
- PyAutoBrain
Autonomy: supervised
Consequence: judge
Unattended: never
Priority: high
Difficulty: medium
Epic: heart-recovery
Phase: 4
Issued: 2026-12-22
Witness: on the replay fixtures the known culprit PR is on the suspect list, or the result says unknown; no wrong cause is ever marked established

Phase 4 of the Homeostasis Recovery epic. Read "Approved plan (2026-12-22)" in `draft/feature/pyautobrain/heart_recovery_epic.md` first. The human merges.

Read-only. Fetch the failing run's report and artifact (Heart's saved report drops the failure class and the `verify_install` check letter), find the last passing run, list the PRs merged between them, and look for an existing task, issue or PR. Mark causes established, probable or unknown. Reuse `_sweep.py`, `stage_failure_summary.py` and the Hands failure classes.

Section 7 of the plan (autonomy policy) is not approved: change no permission, acknowledgement rule, RED override or release gate.
