# Shift reliability 1d: a fresh same-day brief can start after an early close

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
Themes:
- mind-workflow
Difficulty: small
Autonomy: safe
Priority: high
Status: active
Consequence: judge
Witness: `pytest tests/` in PyAutoBrain with new cases — `find_briefs` no longer counts a brief closed by `early_close_ready` as open for the two-open-briefs rule, while a brief still running or awaiting review still counts; `batch brief --new` accepts slot `2026-12-06-pm2` (and `-am2`); the review-minutes-actual gate behaves exactly as before (an existing test, or a new one, shows it still refuses when it refuses today); no reopen route exists
Review-minutes: 5
Unattended: ready
Lane: local-dev
Filed: 2026-12-06
Issued: 2026-12-06
Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/803
Epic: shift-reliability
Phase: 1d
Unblocked 2026-12-06: its gate, phase 1c, MERGED as PyAutoBrain#802 (record `complete/2026/12/shift-reliability-p1c-host-lanes.md`).

Source: shift 2026-12-06-pm (PyAutoMind#619, record `batches/2026-12-06-pm.md`); epic ledger `draft/feature/pyautobrain/shift_reliability_epic.md` (incident numbers below are the ledger's). Filed 2026-12-06 with human approval ("file as epic and then do them in auto mode"); revised 2026-12-06 after adversarial review and the human's rulings R1–R4 (recorded in the ledger). Runs via `--auto` `/start_dev` from a chat session, not via a shift: PyAutoBrain is an organ a shift never edits (`self_organ_why`).

## Background

Incident 6: the shift closed early at 12:42Z (`early_close_ready`) while tasks
were held by ghost claims (incident 3). Once the holds were released it could
not reopen, and `/add` after close is ignored. A follow-up shift was blocked
three ways: `brief --new` refuses slot `2026-12-06-pm2`; a closed-early brief
still counts as open for the "two open briefs" rule (`find_briefs` in
`@PyAutoBrain/agents/conductors/batch/_orchestrator.py`); and the
review-minutes-actual gate.

## Ruling R2 (human, 2026-12-06)

"Fresh brief only". No reopen route of any kind: no `--reopen` verb and no
`/reopen` steering command. The review-minutes-actual gate is kept unchanged.

## Task

1. `find_briefs` treats a closed-early brief as closed for the two-open-briefs
   rule.
2. `brief --new` accepts `-pm2`-style slot suffixes (and `-am2`),
   consistent with the existing slot naming in `batches/` (e.g. 2026-11-19-pm2).
3. Do not touch the review-minutes-actual gate, `/add` after close or the
   close itself.
4. Tests as in the witness; batch AGENTS.md notes the fresh-brief route.
