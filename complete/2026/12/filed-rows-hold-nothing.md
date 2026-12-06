Shift-reliability epic phase 1a, Brain half (incident 3 of shift 2026-12-06-pm): an `active.md` row that was filed and never started no longer holds any repos. Merged 2026-12-06 via human /prm (PyAutoBrain#797, e184c727a1; issue PyAutoBrain#796 closed).

## What shipped
- **PyAutoBrain#797**: a row with status `filed`, no `worktree:` line, no `branch:` key and no repos entry with branch text holds nothing, in both claim readers: `_claims.claim_sections` (batch planner, `_held_for`, `brief --check`, `batch ready`) and `worktree.sh` `worktree_list_claimed` (start_dev conflict guard, repo_cleanup, hygiene). Every other branchless row still holds. Both readers parse an inline `- repos:` line the same way; `_orchestrator._holds_for` is the single hold rule; `brief --check` notes each filed-not-started row and the repos it leaves free.
- Tests: `tests/test_claims_filed_rows.py` incl. Python-vs-awk parity; 20 fail on the old main; full suite 3311 passed. Review CLEAN (second pass), Heart dev GREEN.

## Follow-ups
- Mind half of 1a: PyAutoMind#622 (REFERENCE.md + community filing path), pending merge.
- Phase 1b (`draft/feature/pyautobrain/shift_reliability_p1b_queue_coverage_and_forecast.md`) is unblocked.

## Original prompt

# Shift reliability 1a: a `status: filed` row with no worktree or branch holds nothing

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
Themes:
- mind-workflow
Difficulty: medium
Autonomy: safe
Priority: high
Status: draft
Consequence: judge
Witness: `pytest tests/` in PyAutoBrain with new cases — an active.md fixture holding two `status: filed` rows with no `worktree:` and no branch key (shaped like interferometer-dirty-map-noise / ep-scaling-community-48, including the inline `- repos:` form) over PyAutoFit/PyAutoArray/PyAutoGalaxy/PyAutoLens yields no hold from `claim_sections`, `_held_for`, `batch brief --check`, `batch ready` and `worktree.sh` `worktree_list_claimed`; a branchless row with any other status (a legacy canonical-checkout claim, `worktree.sh` ~460) still holds; a row with a worktree or branch still holds; a `(no branch …)` row keeps today's behaviour; and a parity test feeds the same fixtures to the Python reader and the awk reader and asserts identical claimed-repo sets
Review-minutes: 10
Unattended: ready
Lane: local-dev
Filed: 2026-12-06
Issued: 2026-12-06
Epic: shift-reliability
Phase: 1a

Source: shift 2026-12-06-pm (PyAutoMind#619, record `batches/2026-12-06-pm.md`); epic ledger `draft/feature/pyautobrain/shift_reliability_epic.md` (incident numbers below are the ledger's). Filed 2026-12-06 with human approval ("file as epic and then do them in auto mode"); revised 2026-12-06 after adversarial review. Runs via `--auto` `/start_dev` from a chat session, not via a shift: PyAutoBrain is an organ a shift never edits (`self_organ_why`).

## Background

Incident 3: two `status: filed` active.md rows with no worktree or branch
(interferometer-dirty-map-noise, ep-scaling-community-48) held PyAutoFit,
PyAutoArray, PyAutoGalaxy and PyAutoLens for the whole shift. Four planned
tasks were blocked and the digest showed 216 backlog drafts skipped; the shift
then closed early (incident 6). The only way out was the manual
`(no branch …)` marker (PyAutoBrain#742).

Claims are read in two places that already disagree:

- Python: `@PyAutoBrain/agents/conductors/batch/_claims.py`
  (`claim_sections`, `_not_a_claim`), used by `_orchestrator.py` `_held_for`,
  `brief --check` and `batch ready`.
- awk: `@PyAutoBrain/bin/worktree.sh` `worktree_list_claimed`, which already
  differs from the Python reader on inline `- repos:` lines.

Branchless rows are not all ghosts. Legacy canonical-checkout claims
(`worktree.sh` ~460) have no worktree or branch and must keep holding.

## Task

1. One narrow rule: a row whose status is `filed` and which has no
   `worktree:` and no branch key is not a claim. Every other branchless row
   still holds. Keep the existing `(no branch …)` and parked-section readings.
2. Apply it in BOTH readers, the Python `_claims.py` and the awk
   `worktree_list_claimed`, and fix the inline `- repos:` difference while
   there. All Python callers go through `_claims.py`; remove duplicated hold
   logic rather than patching each copy.
3. A parity test runs both readers over the same fixtures (including inline
   `- repos:`, legacy canonical-checkout, `(no branch …)` and parked rows)
   and asserts the same claimed repos.
4. `brief --check` names rows it skipped as filed-not-started, so the human
   sees why a repo is free.
5. Tests as in the witness. Docs: the batch conductor AGENTS.md section on claims.

The Mind half (filed rows carry the marker) is a separate prompt:
`draft/feature/pyautomind/shift_reliability_p1a_filed_rows_no_branch_marker.md`.
