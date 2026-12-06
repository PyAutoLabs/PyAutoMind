Shift-reliability epic phase 1a, Mind half: hand-filed and community `active.md` rows carry the `(no branch …)` marker. Merged 2026-12-06 via human /prm, unchanged (PyAutoMind#622, 3d8d35a550; issue PyAutoMind#621 closed). A mechanical dashboard regen commit (f324811f7) rode along before merge.

## What shipped
- **PyAutoMind#622**: REFERENCE.md's `active.md` schema documents the `(no branch …)` marker for a `status: filed` row and the block-list `repos:` form (no `: ` anywhere on a marker line; claiming the row deletes the marker); the community / start_dev_for_user filing path shows a filed row written that way; `skills/create_issue/SKILL.md` links the rules.
- Gate: PyAutoMind 1078 passed, 1 skipped; independent Opus review FINDINGS → minors fixed, re-review CLEAN with the Witness gap on Brain filing text as a flagged decision; Heart dev GREEN.

## Follow-ups
- The Witness clause on the Brain's own filing text is met by `draft/feature/pyautobrain/shift_reliability_p1a_brain_filing_text_marker.md` (filed by this PR).
- The Brain half shipped as PyAutoBrain#797 (`complete/2026/12/filed-rows-hold-nothing.md`).

## Original prompt

# Shift reliability 1a (Mind half): hand-filed and community rows carry the no-branch marker

Type: feature
Target: PyAutoMind
Repos:
- PyAutoMind
Themes:
- mind-workflow
Difficulty: small
Autonomy: safe
Priority: high
Status: active
Consequence: glance
Witness: REFERENCE.md's "`active.md` schema" section documents the `(no branch …)` marker for a `status: filed` row and the block-list `repos:` form (no inline `- repos:`); the community / start_dev_for_user filing instructions show a filed row written with that marker; `grep -rn "no branch" REFERENCE.md` and the filing skill's text show it; `python3 scripts/lifecycle.py check` stays clean
Review-minutes: 3
Unattended: ready
Lane: any
Filed: 2026-12-06
Issued: 2026-12-06
Epic: shift-reliability
Phase: 1a

Source: shift 2026-12-06-pm (PyAutoMind#619, record `batches/2026-12-06-pm.md`); epic ledger `draft/feature/pyautobrain/shift_reliability_epic.md` (incident numbers below are the ledger's). Filed 2026-12-06 with human approval ("file as epic and then do them in auto mode"); retargeted 2026-12-06 after adversarial review. Runs via `--auto` `/start_dev` from a chat session, not via a shift: PyAutoMind is an organ a shift never edits (`self_organ_why`).

## Background

Incident 3: two `status: filed` active.md rows with no worktree or branch
(interferometer-dirty-map-noise, ep-scaling-community-48) held four libraries
and blocked four planned tasks; the `(no branch …)` marker (PyAutoBrain#742)
was the manual unblock. The Brain half
(`draft/feature/pyautobrain/shift_reliability_p1a_branchless_rows_hold_nothing.md`)
makes such rows hold nothing; this half makes the filing path say so explicitly.

The ghost rows did not come from `create_issue`: its step-4 template writes
no repos line. They came from hand-written community filings with an inline
`- repos:` line (commits 016550234, d56ef8f34), on the community /
`start_dev_for_user` filing path.

## Task

1. REFERENCE.md's `active.md` schema documents the `(no branch …)` marker for
   a filed row with no branch yet (removed when `start_library` /
   `start_workspace` records the real branch) and the block-list `repos:`
   form.
2. The community / `start_dev_for_user` filing instructions (find where the
   two commits above got their row shape: Brain `skills/community`,
   `skills/start_dev_for_user`, or Mind text they cite) write filed rows
   with the marker. If the instructions live in Brain, note the exact lines
   in the PR and file a small Brain follow-up under this epic rather than
   editing Brain from this prompt.
3. Skill/doc text only; no change to Brain readers. Do not rewrite the two
   historical rows' commits.
