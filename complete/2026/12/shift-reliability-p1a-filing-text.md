Shift reliability phase 1a, Brain text follow-up. Merged 2026-12-07 as PyAutoBrain#812 (97e259aca3) via human /prm; issue PyAutoBrain#809 closed.

What shipped:
- `skills/community/community.md` (Boundary, "No new state") and `skills/start_dev_for_user/reference.md` (step 4, partial entry) each gain one sentence pointing a filed-but-not-started `active.md` row at Mind REFERENCE.md → "Filed, not started (`status: filed`)": block-list `repos:` with the `(no branch …)` marker. Linked, not copied. Text only; the reader half shipped as PyAutoBrain#797.

Gates at PR-open: witness `grep -n "no branch"` hits both files; `pytest tests/` 3381 passed, 1 skipped; Heart dev-ship GREEN; CI pytest 3.12 + 3.13 green. No independent review leg recorded.

Remaining scope (not shipped; the approved plan left these two prompt edits out): a third pointer in `skills/start_dev_for_user/start_dev_for_user.md` step 6, and the "claim line replaces that repo's `(no branch …)` marker line" text in the `start_library` and `start_workspace` skills. Re-filed as `draft/feature/pyautobrain/shift_reliability_p1a_brain_filing_text_remainder.md`.

## Original prompt

# Shift reliability 1a follow-up (Brain): community filing text cites the filed-row form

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
Witness: `skills/community/community.md` and `skills/start_dev_for_user/reference.md` each point a filed-but-not-started `active.md` row at Mind REFERENCE.md "Filed, not started (`status: filed`)" (block-list `repos:`, `(no branch …)` marker); `grep -n "no branch" skills/community/community.md skills/start_dev_for_user/reference.md` shows it
Review-minutes: 2
Unattended: ready
Lane: any
Filed: 2026-12-06
Issued: 2026-12-07
Epic: shift-reliability
Phase: 1a

Source: follow-up from the Mind half of phase 1a (PyAutoMind#621), which documented the filed-row form in Mind REFERENCE.md and `skills/create_issue` step 4. That prompt said to file this rather than edit Brain from Mind.

## Background

The two ghost rows of incident 3 (commits 016550234, d56ef8f34) were community
filings written by hand: `create_issue` (its "prompt: file issue for …" push
message) plus a hand-added `status: filed` and an inline `- repos:` line. No
Brain text tells a community filing what row shape to write, so the shape was
invented each time. The exact Brain lines:

- `PyAutoBrain/skills/community/community.md` ~L143-145 (Boundary, "No new
  state"): "in-flight dev state is the `user-facing: true` entry in
  `PyAutoMind/active.md`" — says nothing about a filed-not-started row.
- `PyAutoBrain/skills/start_dev_for_user/reference.md` ~L60-66 (step 4,
  partial `active.md` entry, "no worktree/repos/session", `status:
  awaiting-info`) — fine as written, but has no rule for a row that does list
  repos before a branch exists.
- `PyAutoBrain/skills/start_dev_for_user/start_dev_for_user.md` ~L88 (step 6,
  "Both carry `user-facing: true`").

## Task

1. In the two `start_dev_for_user` places and the community Boundary line,
   add one sentence: a row registered before work starts is `status: filed`,
   and any repos it names use the block list with the `(no branch …)` marker,
   per Mind REFERENCE.md → "Filed, not started (`status: filed`)". Link it;
   do not copy the rules.
2. `skills/start_workspace` (step that says "extend `repos:`") and
   `skills/start_library` (the step that rewrites the entry): say the claim
   line replaces that repo's `(no branch …)` marker line, which is deleted
   (REFERENCE.md "When the task starts").
3. Text only; no reader change (the reader half shipped as
   PyAutoBrain#797, `complete/2026/12/filed-rows-hold-nothing.md`).
