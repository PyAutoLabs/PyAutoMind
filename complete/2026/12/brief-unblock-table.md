From the 2026-12-10-pm shift review (`Science/scratch/shift_review_2026-12-10/`). PR 1 of 2: the check-time half shipped; the digest half is re-filed as `draft/feature/pyautobrain/unblock_table_in_digest_and_answered_rulings.md`. Attended session; plan approved in chat; human /prm the same evening.

- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/852
- completed: 2026-12-10
- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/853

- What shipped (PyAutoBrain#853, merge commit 52601161a): `batch brief --check` gains two reporting-only outputs.
  - Goal reach: per goal (the maintenance goal apart), the startable and held drafts that serve it, by `epics:` or `tags:`, or by a strict word match (the repo the goal names, plus another goal word in the title or filename). A goal nothing can serve gets a warning with the reason.
  - "Unblock before Go": one row per blocker only the human can clear. Rows are open rulings, claims grouped by task, claims whose PRs await /prm (status contains `awaiting-merge` or `awaiting-review`, with a PR not marked merged), and queued epics with no next-phase draft. Columns are age, drafts held, queue entries held and the action. Sorted by drafts held, then age.
  - `/shift` step 3 relays the table.
- The check's `ok`, exit code and `errors` are unchanged, including when the report raises. Nothing on the check path calls GitHub.
- Code: new `agents/conductors/batch/_unblock.py`; `_batch.check_plan` keeps `surveyed` and `holders` in the plan dict; `_batch.unblock_report`; `claim_sections` returns `issued`, `status`, `merged_prs`; `_questions.by_task` and `read_origin` take `asked=`.
- Tests: 25 new (unit, and the witness replaying Mind `2a116b15`: 77, 35 and 13 drafts held, ten rulings with ages). 557 targeted existing tests passed after the last commit; the full suite (3834 passed) ran on the first three commits. CI green on 3.12 and 3.13.
- Independent review (separate Opus session): FINDINGS. Fixed before the PR: `awaiting-merge` claims got no /prm row; table cells were not escaped. Accepted as they are: a /prm claim holding no drafts gets no row; goal reach does not count a named task whose title does not match; "drafts held" includes epic ledger files.
- Not checked: a live `/shift` launch relaying the table.
- First live reading, 2026-12-10: seven rows, headed by `cluster-critical-curve-speed` (89 drafts) and this session's own two tasks (42 and 25).

## Original prompt

# Brief check: warn on a goal with no reachable task, and list human-only blockers by work unlocked

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
Difficulty: medium
Autonomy: supervised
Priority: high
Status: formalised
Filed: 2026-12-10
Issued: 2026-12-10
Consequence: judge
Witness: a test replays the 2026-12-10-pm Mind state (Mind 2a116b15) through `batch brief --check` and shows (a) a warning that goal 1 ("Fix 3 bugs in the PyAutoMind dashboard in every orchestrator run") has no named task, no `epics:` or `tags:` and no matching draft, and (b) an "Unblock before Go" list whose rows are sorted by drafts held and include the claim `cluster-critical-curve-speed` (77 drafts), the claim `multi-galaxy-hard-pixelized` (35), the PR euclid_strong_lens_modeling_pipeline#147 awaiting /prm (13) and the ten open rulings with their age in days; the check's pass or refuse result is unchanged by either
Review-minutes: 10
Unattended: never
Lane: any

Source: the review of shifts 2026-12-08-pm and 2026-12-10-pm, section 6 change 3
(`Science/scratch/shift_review_2026-12-10/review.md` on the laptop; shift issues
PyAutoMind#629 and #633). Filed at the human's request, 2026-12-10.

`Unattended: never` because this is the launch gate, the shift's own code (organ
rule).

This builds on the readiness pass (`batch ready`, `_ready.py`, PyAutoBrain#674),
which already files one `ruling` per gate on a queued task. It adds what that pass
does not say: which goals nothing serves, and which blockers are worth clearing
first. Related: `draft/feature/pyautobrain/shift_decisions_sheet.md` is the sheet
after a shift; this is the missing half of the sheet before one.

## Why

At launch the human sees the plan for the tasks that will start. Nothing shows
what will not start, or what one action of theirs would let in.

- **A goal no task can serve.** Goal 1 headed both briefs
  (`batches/2026-12-10-pm.md:21`, `batches/2026-12-08-pm.md:16`). Neither shift
  fixed a dashboard bug, and neither could: no draft in Mind is a Mind dashboard
  bug, `goals.md` gives the goal no `epics:` or `tags:`, and the planner ranks
  from the queue, not from goals (`goals.md:16-17`). Nothing said so.
- **Rulings counted, not shown.** Both digests end "The next shift needs 10
  rulings from you." They were the same ten (Q32 to Q34, Q36, Q38, Q42 to Q45,
  Q50). Nine were filed on 11-26 and 11-27 and sat 13 to 14 days across 8 shifts, until
  they were answered in one sitting on 12-10. Queue entry 2 and three epics
  waited on them.
- **One PR holding 13 drafts.** euclid_strong_lens_modeling_pipeline#147 has
  awaited /prm since 12-02. Heart reported it as "open PR 8d old", with nothing
  to say it was also a claim holding 13 drafts.
- **Claims as a run-on line.** The digest reports 134 skipped drafts in one
  line that names eight of them (`batches/2026-12-10-pm.md:357`). It never says
  "77 of them wait on one claim".
- **An answer that did not reach the inbox.** The human answered the slice 2
  question on PyAutoArray#725 on 12-08. The inbox entry (Q52) and the "parked"
  row in `active.md` stayed open until 12-10, so the 12-10 brief was composed on
  stale state.

## What

All of it is reporting. No new gate, and no change to what the check refuses.

1. **Goal reach.** For each goal in the brief, count the named tasks and the
   startable drafts that serve it (its `epics:`, its `tags:`, and failing those a
   match on the goal's words). A goal with none gets a warning at `brief --check`
   and a line at the top of the digest: "goal N: nothing this shift can do for
   it", with the reason (no draft, all drafts held, no epic or tag).
2. **Unblock before Go.** One table in the `brief --check` output, which `/shift`
   step 3 relays: one row per blocker that only the human can clear, sorted by
   the work it holds.
   - kinds: an open ruling, a claim row (grouped by claimant), a PR awaiting
     /prm, an epic with no draft for its next phase, a question answered on the
     issue but still open in the inbox;
   - columns: the blocker, its age, the drafts and queue entries it holds, and
     the one action that clears it (`/questions Q42`, `/prm <PR>`, "run the
     epic's Continue prompt").
3. **The same table in the digest**, in place of the per-draft run-on lines,
   which move below it in a collapsed block.
4. **Close the loop on answers.** When a review session records a ruling on an
   issue for a parked task, the same step answers the inbox entry. If that
   belongs to `/questions` or `/prm` rather than here, say so in the plan and
   file it there.

## Questions for the human before planning

- Goal 1 as written asks for three dashboard bugs "in every orchestrator run".
  Should a shift look for them itself (a standing task that inspects the
  dashboard and fixes what it finds), or only work drafts you have filed? This
  task only reports the gap; closing it is a separate decision.
- Should a goal with nothing reachable stay a warning, or should the check ask
  for your "Go anyway"?
- Is the table wanted on the dashboard too, or only at launch and in the digest?

## Out of scope

- Releasing stale claims (the claims gate task, filed the same day).
- The maintenance caps (filed the same day).
- The decisions sheet after a shift (the related draft above).

<!-- formalised by the Intake (Conception) Agent on 2026-12-10 from file:/tmp/claude-1000/-home-jammy-Code-PyAutoLabs/7318131b-b7d4-4524-b41d-0b74e5a68378/scratchpad/prompts/p3.md -->

## Corrections from planning, 2026-12-10

A read-only planning pass the same evening found the following.

- `brief --check` lives in `_batch._main_brief` (`_batch.py:2980-3203`), not in
  `_brief.py`.
- Two PRs. The first is goal reach and the offline table at the check, with the
  Witness replay. The second is the digest table and the "answered on the issue"
  blocker, which needs a GitHub read and so cannot be in the offline check.
- Item 4 (closing the inbox entry when a ruling is recorded on the issue) belongs
  to `/questions` and `/prm`. File it separately.
- The row holding 13 drafts is the claim `witt-wynne-b-norm-sky-pa`. Its PR row
  names both PRs: euclid_strong_lens_modeling_pipeline#147 and
  ECLIPSE_lens_catalogue#14.
- The counts 77, 35 and 13 come from the shift's tick counters. Confirm them
  through `check_plan` on a Mind 2a116b15 worktree before fixing them in the test.
- With no `epics:` or `tags:`, match a goal to drafts strictly (the repo the goal
  names, plus another goal word in the title). 44 drafts mention "dashboard".

