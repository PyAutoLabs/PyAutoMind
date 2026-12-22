# Recovery playbooks for the six failure classes

Type: feature
Target: pyautobrain
Repos:
- PyAutoBrain
Autonomy: supervised
Consequence: judge
Unattended: never
Priority: high
Difficulty: large
Epic: heart-recovery
Phase: 7
Witness: each class replays to the right action, and the refusals in section 8 of the plan are tested

Phase 7 of the Homeostasis Recovery epic. Read "Approved plan (2026-12-22)" in `draft/feature/pyautobrain/heart_recovery_epic.md` first. The human merges.

Classes A to F of the epic, reusing /review_release, verify_install and the ship workflows, all within existing permissions. Confirm whether a rehearsal that fails before integration ever turns Heart RED. Slice before starting.

Section 7 of the plan (autonomy policy) is not approved: change no permission, acknowledgement rule, RED override or release gate.
