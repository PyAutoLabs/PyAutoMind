# Heart incidents: replay fixtures from real REDs

Type: feature
Target: pyautobrain
Repos:
- PyAutoBrain
Autonomy: supervised
Consequence: judge
Unattended: never
Priority: high
Difficulty: small
Epic: heart-recovery
Phase: 1
Witness: a test loads all 8 fixtures and checks each names its source run and its expected class, cause and owner

Phase 1 of the Homeostasis Recovery epic. Read "Approved plan (2026-12-22)" in `draft/feature/pyautobrain/heart_recovery_epic.md` first. The human merges.

Save trimmed evidence for incidents 17, 16, 18, 15, 9, 13, 12 and 2 of the survey (runs: Release Integrate 50714107706, 50431550999, 50899300935, 49297890372, 45805219063; Workspace Smoke 50778088927; PyAutoFit 48783577293; the reasons in batches/2026-12-10-pm.md; PyAutoHeart#258) as test fixtures, with the taxonomy.

**Deadline:** October run artifacts start expiring on 2026-12-30, and the saved reports in `~/.pyauto-heart/validation_history/` exist only on the laptop. If PyAutoBrain is still claimed near that date, copy the evidence somewhere durable first.

Section 7 of the plan (autonomy policy) is not approved: change no permission, acknowledgement rule, RED override or release gate.
