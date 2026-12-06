Shift-reliability epic phase 2, Heart half: a report-only check that says when the shared PyAutoMind checkout is dirty with a change already on origin/main. Merged 2026-12-06 via human /prm (PyAutoHeart#396, 5ee0c2e6ed; issue PyAutoHeart#395 closed).

## What shipped
- **PyAutoHeart#396**: new `heart/checks/mind_checkout_lag.py` reports each modified tracked file as `identical` or `contained` (clean three-way `git merge-file` into origin/main's version, in a private temp dir) plus the behind count. Read-only (no fetch/stash/reset, `--no-optional-locks`), report-only: `worktree_drift.json` gains `mind_checkout_lag`, the board's Worktree drift row a detail line; verdicts unchanged. `REFERENCE.md` lists it.
- Tests: `tests/test_mind_checkout_lag.py` (8); full Heart suite 1770 passed. Review CLEAN on re-review.

## Follow-ups
- Phase 2 Brain half (`draft/feature/pyautobrain/shift_reliability_p2_watcher_reads_origin_main.md`) stays in the Brain chain.

## Original prompt

# Shift reliability 2 (Heart): report a shared Mind checkout that is dirty with a change already on origin/main

Type: feature
Target: PyAutoHeart
Repos:
- PyAutoHeart
Themes:
- mind-workflow
Difficulty: small
Autonomy: safe
Priority: normal
Status: draft
Consequence: judge
Witness: Heart unit test with a fixture Mind repo — a working-tree edit to active.md whose content is already on origin/main (and the checkout behind) makes the new check report "shared Mind checkout dirty with a change already on origin/main" naming the file and commits-behind count, with no effect on the readiness verdict colour; a clean, current checkout reports nothing
Review-minutes: 5
Unattended: ready
Lane: local-dev
Filed: 2026-12-06
Issued: 2026-12-06
Epic: shift-reliability
Phase: 2

Source: shift 2026-12-06-pm (PyAutoMind#619, record `batches/2026-12-06-pm.md`); epic ledger `draft/feature/pyautobrain/shift_reliability_epic.md` (incident numbers below are the ledger's). Filed 2026-12-06 with human approval ("file as epic and then do them in auto mode"). Runs via `--auto` `/start_dev` from a chat session, not via a shift: PyAutoHeart is an organ a shift never edits (`self_organ_why`).

## Background

Incident 1: on 2026-12-06-pm the shared Mind checkout sat 16 commits behind
origin/main, held back by a stale uncommitted active.md edit whose change was
already on main. The watcher read the old working tree and ignored a pushed
brief; incident 2's `PYAUTO_WT_FORCE=1` came from the same lag. The Brain
half (`draft/feature/pyautobrain/shift_reliability_p2_watcher_reads_origin_main.md`)
makes the tick read the brief from origin/main instead of the working tree; this check makes the drift visible.

## Task

1. A report-only Heart check (follow the existing local-checkout checks'
   shape) that fetches Mind, compares the shared checkout's dirty files with
   origin/main, and reports a dirty file whose working-tree content already
   matches (or is contained in) origin/main, plus how far behind the checkout is.
2. Report-only: it never changes the verdict colour and never touches the checkout.
3. Test as in the witness; Heart REFERENCE.md lists the check.
