# Recovery mode in Auto: compose step, `/shift --recovery`, question and digest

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
Phase: 5
Issued: 2026-12-22
Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/932
Witness: with Heart RED and no Homeostasis share, every RED reason still ends with an owner and a next step; an unanswered question is asked once

Phase 5 of the Homeostasis Recovery epic. Read "Approved plan (2026-12-22)" in `draft/feature/pyautobrain/heart_recovery_epic.md` first. The human merges.

Runs before task allocation and before the launch gate, whatever the shares. Adds a standalone `/shift --recovery`, one questions-inbox entry per needed decision, and an optional digest section. The watcher tick still reads no Heart, and the `heart-ack:` rules are unchanged.

Section 7 of the plan (autonomy policy) is not approved: change no permission, acknowledgement rule, RED override or release gate.
