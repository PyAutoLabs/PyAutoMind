# Shift reliability 1a (Mind half): create_issue writes filed rows with the no-branch marker

Type: feature
Target: PyAutoMind
Repos:
- PyAutoMind
Themes:
- mind-workflow
Difficulty: small
Autonomy: safe
Priority: high
Status: draft
Consequence: glance
Witness: `grep -n "no branch" skills/create_issue/SKILL.md` shows step 4's active.md template carrying the `(no branch …)` marker for a filed row, the REFERENCE.md "`active.md` schema" section documents it, and `python3 scripts/lifecycle.py check` stays clean
Review-minutes: 3
Unattended: ready
Lane: any
Filed: 2026-12-06
Epic: shift-reliability
Phase: 1a

Source: shift 2026-12-06-pm (PyAutoMind#619, record `batches/2026-12-06-pm.md`); epic ledger `draft/feature/pyautobrain/shift_reliability_epic.md` (incident numbers below are the ledger's). Filed 2026-12-06 with human approval ("file as epic and then do them in auto mode").

## Background

Incident 3: two `status: filed` active.md rows with no worktree, branch or PR
(interferometer-dirty-map-noise, ep-scaling-community-48) held four libraries
and blocked four planned tasks; the `(no branch …)` marker (PyAutoBrain#742)
was the manual unblock. The Brain half
(`draft/feature/pyautobrain/shift_reliability_p1a_branchless_rows_hold_nothing.md`)
makes such rows hold nothing; this half makes the filing path say so explicitly.

Rows are written by `@PyAutoMind/skills/create_issue/SKILL.md` step 4
("Register the task in active.md"). Check intake and any script that appends
active.md rows (`scripts/`) for the same template.

## Task

1. Step 4's template (and any other path that writes a filed row with no
   branch yet) writes the `(no branch …)` marker in the branch key, removed
   when `start_library` / `start_workspace` records the real branch.
2. Document the marker in REFERENCE.md's `active.md` schema.
3. Skill/doc text only; no change to Brain readers.
