Phase 5 of the heart-recovery epic: Recovery inside `/shift`. Shipped in PyAutoBrain#937, run with `--auto`, merged on the human's word.

- Every compose looks at Heart's failures before allocating work, whether or not Homeostasis has a share; each RED reason ends with an owner and a next step under `## Recovery`. `/shift --recovery` does the same alone, as a preview unless told to save.
- The launch gate is unchanged: nothing fills or replaces `heart-ack:`, and `brief --check` agrees with and without the section.
- Decision accepted at merge: Recovery files no task for a failure that the keep-Heart-green lane or the maintenance writer can file. The issue said every incident without a task gets one; that took work Homeostasis could fix unattended.
- An incident seen on both the laptop and the published feed closes only when both read clear.
- Five review passes found ten must-fixes, all fixed with tests.
- CI was red once on an unrelated clock-dependent Cortex test; re-run on the human's word. The fix for that test is PyAutoBrain#938.

Known limits: a missing or unreadable incident record loses the hold of a started incident task, so a second task can be filed beside it; any mention of an incident draft's filename in `active.md` holds its checks. `_recovery.py` is about 850 lines.

Next: phase 6 (PyAutoBrain#933), verified recovery and the Heart incidents section, stacked on this.

## Original prompt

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
