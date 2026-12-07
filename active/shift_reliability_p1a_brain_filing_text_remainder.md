# Shift reliability 1a follow-up, remainder (Brain): the last two filed-row text edits

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
Themes:
- mind-workflow
Difficulty: small
Autonomy: safe
Priority: medium
Status: draft
Consequence: glance
Witness: `grep -n "no branch" skills/start_dev_for_user/start_dev_for_user.md skills/start_library/*.md skills/start_workspace/*.md` shows the step-6 pointer and the "claim line replaces the marker" sentence in both start skills
Review-minutes: 2
Unattended: ready
Lane: any
Filed: 2026-12-07
Issued: 2026-12-07
Epic: shift-reliability
Phase: 1a

- Status: split out of `shift-reliability-p1a-filing-text` at close-out — the community and `start_dev_for_user/reference.md` pointers shipped in `complete/2026/12/shift-reliability-p1a-filing-text.md` (PyAutoBrain#812); this is what remains. The approved plan for #812 left these two edits out.

## Task

1. `skills/start_dev_for_user/start_dev_for_user.md` step 6 (~"Both carry
   `user-facing: true`"): add the same one-sentence pointer #812 added
   elsewhere — a row registered before work starts is `status: filed`, and any
   repos it names use the block list with the `(no branch …)` marker, per Mind
   REFERENCE.md → "Filed, not started (`status: filed`)". Link it; do not copy
   the rules.
2. `skills/start_workspace` (the step that says "extend `repos:`") and
   `skills/start_library` (the step that rewrites the entry): say the claim
   line replaces that repo's `(no branch …)` marker line, which is deleted
   (REFERENCE.md "When the task starts").
3. Text only; no reader change (reader half: PyAutoBrain#797).
