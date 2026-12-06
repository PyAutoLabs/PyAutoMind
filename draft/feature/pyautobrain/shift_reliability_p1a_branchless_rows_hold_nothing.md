# Shift reliability 1a: an active.md row with no worktree, branch or PR holds nothing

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
Witness: `pytest tests/` in PyAutoBrain with new cases — an active.md fixture holding two `status: filed` rows with no `worktree:`, branch or PR key (shaped like interferometer-dirty-map-noise / ep-scaling-community-48) over PyAutoFit/PyAutoArray/PyAutoGalaxy/PyAutoLens yields no hold from `claim_sections`, `_held_for`, `batch brief --check` and `batch ready`, while a row with a branch or PR still holds its repos and a `(no branch …)` row keeps today's behaviour
Review-minutes: 10
Unattended: ready
Lane: local-dev
Filed: 2026-12-06
Epic: shift-reliability
Phase: 1a

Source: shift 2026-12-06-pm (PyAutoMind#619, record `batches/2026-12-06-pm.md`); epic ledger `draft/feature/pyautobrain/shift_reliability_epic.md` (incident numbers below are the ledger's). Filed 2026-12-06 with human approval ("file as epic and then do them in auto mode").

## Background

Incident 3: two `status: filed` active.md rows with no worktree, branch or PR
(interferometer-dirty-map-noise, ep-scaling-community-48) held PyAutoFit,
PyAutoArray, PyAutoGalaxy and PyAutoLens for the whole shift. Four planned
tasks were blocked and the digest showed 216 backlog drafts skipped; the shift
then closed early (incident 6). The only way out was the manual
`(no branch …)` marker (PyAutoBrain#742).

Holds come from `@PyAutoBrain/agents/conductors/batch/_claims.py`
(`claim_sections`, `_not_a_claim`) and
`@PyAutoBrain/agents/conductors/batch/_orchestrator.py` `_held_for`.

## Task

1. One shared rule in `_claims.py`: a row with no worktree, no branch and no
   PR key is not a claim (it is registered intent, not work in flight). Keep
   the existing `(no branch …)` and parked-section readings.
2. Every reader uses that rule: the planner, the watcher, `batch brief --check`
   and `batch ready`. Remove any duplicated hold logic rather than patching
   each copy.
3. `brief --check` names rows it skipped as non-claims, so the human sees why
   a repo is free.
4. Tests as in the witness. Docs: the batch conductor AGENTS.md section on claims.

The Mind half (create_issue writing filed rows with the marker) is a separate
prompt: `draft/feature/pyautomind/shift_reliability_p1a_filed_rows_no_branch_marker.md`.
