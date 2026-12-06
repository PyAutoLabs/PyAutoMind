# Shift reliability 1d: reopen a closed-early shift, and let a same-day follow-up start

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
Witness: `pytest tests/` in PyAutoBrain with new cases — a brief closed by `early_close_ready` before its review-at reopens via the new route (`/reopen` steering command and/or `batch brief --reopen`) and then accepts `/add`; `find_briefs` no longer counts a closed-early brief as open for the two-open-briefs rule; `batch brief --new` accepts slot `2026-12-06-pm2`; the review-minutes-actual gate behaves as the PR's recorded decision says
Review-minutes: 10
Unattended: ready
Lane: local-dev
Filed: 2026-12-06
Epic: shift-reliability
Phase: 1d
Blocked-by: draft/feature/pyautobrain/shift_reliability_p1c_host_lanes.md (same batch-conductor files; ship 1c first)

Source: shift 2026-12-06-pm (PyAutoMind#619, record `batches/2026-12-06-pm.md`); epic ledger `draft/feature/pyautobrain/shift_reliability_epic.md` (incident numbers below are the ledger's). Filed 2026-12-06 with human approval ("file as epic and then do them in auto mode").

## Background

Incident 6: the shift closed early at 12:42Z (`early_close_ready`) while tasks
were held by ghost claims (incident 3). Once the holds were released it could
not reopen, and `/add` after close is ignored. A follow-up shift was blocked
three ways: `brief --new` refuses slot `2026-12-06-pm2`; a closed-early brief
still counts as open for the "two open briefs" rule (`find_briefs` in
`@PyAutoBrain/agents/conductors/batch/_orchestrator.py`); and the
review-minutes-actual gate.

## Task

1. A reopen route for a closed-early brief before its `review-at`: a
   `/reopen` steering command (`_steer.py`) and/or `batch brief --reopen`.
   Reopening records an event and lets `/add` work again.
2. `find_briefs` treats a closed-early brief as closed.
3. `brief --new` accepts `-pm2`-style slots (and `-am2`), consistent with
   the existing slot naming in `batches/` (e.g. 2026-11-19-pm2).
4. Decide whether review-minutes-actual should gate a same-day follow-up of a
   closed-early shift. Keep the gate unless the ledger docs
   (`PyAutoMind/REFERENCE.md` review-cost model, batch AGENTS.md) justify an
   exception; record the decision and its reasoning in the PR.
5. Tests as in the witness; cockpit skill / batch AGENTS.md updated.
