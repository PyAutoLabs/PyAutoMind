# Unblock table in the digest, and rulings answered on an issue but still open in the inbox

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Filed: 2026-12-10
Consequence: judge
Witness: a digest test fed the 2026-12-10-pm counters renders the "Unblock before Go" table and a "goal 1: nothing this shift can do" line near the top, with the old run-on claim lines inside a `<details>` block and `_digest.validate()` still passing; and a test with a ruling answered on its issue but still open in `questions.md` shows that entry as a blocker row whose action is `/questions Q<n>`
Review-minutes: 10
Unattended: never
Lane: any

- Status: split out of `brief-unblock-table` at close-out. The check-time half
  shipped in `complete/2026/12/brief-unblock-table.md` (PyAutoBrain#853); this
  is what remains of PyAutoBrain#852's plan.

## What

1. **The table in the digest.** Store per-claim counts and goal reach in the
   watcher's counters (`backlog_gates`, `_orchestrator.py` about line 3099) and
   render the same table in `_digest.backlog_gate_lines` (`_digest.py` about
   line 1480), with a "goal N: nothing this shift can do" line after the
   process line. Move the existing run-on lines into a `<details>` block. Table
   rows start with `|`, never `- `: a `- ` line there is read as a pick
   (`validate`, `_digest.py` about line 2043).
2. **Answered on the issue, still open in the inbox.** A ruling or question
   whose issue carries the human's answer, but whose `questions.md` entry is
   still open, is a blocker row. This needs one GitHub comments read per open
   entry with an `issue:` (`gh_issue_comments`, `_orchestrator.py` about line
   3752), so it runs in the watcher and the digest, not in the offline check.
   Evidence: PyAutoArray#725 was answered on 2026-12-08 at 17:44Z; inbox Q51 and
   Q52 stayed open until 2026-12-10 19:10Z, and the 12-10 brief still showed
   the slice as parked.
3. **Close the inbox entry when the answer is recorded.** `/questions` and
   `/prm` should close the matching entry when a ruling is recorded on an
   issue. This may be better as its own small task; decide at planning.
4. **A small existing bug.** The digest's skipped-drafts line names eight
   drafts (`SUMMARY_NAMES=8`, `_digest.py` about line 1520) with no "+N more"
   suffix, unlike its sibling lines.

## Notes from the first half

- `_unblock.py` already has `goal_reach`, `unblock_rows` and `render`; reuse
  them. `render` escapes cells.
- `/prm` rows come from a claim whose status contains `awaiting-merge` or
  `awaiting-review` and that has a PR not marked merged.
- Accepted in review and open to change here: a claim awaiting /prm that holds
  no drafts gets no row; goal reach does not count a named task whose title
  does not match the goal.

## Out of scope

- Any change to what the check refuses or what the planner selects.
