# Shift reliability 1b: brief covers the whole queue and forecasts an early close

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
Witness: `pytest tests/` in PyAutoBrain with new cases — with a queue.md fixture whose #1 is a judge-tier standalone prompt (shaped like `draft/bug/autofit/blas_thread_oversubscription_multiprocess_searches.md`), `batch brief --new` includes it in scope, while `Autonomy: human-required`, `Unattended: never` and an open `Blocked-by:` are still excluded; `batch brief --check` prints one fate line per queue.md entry (taken / why not + one-line fix) and a "likely to close early" warning when the forecast startable work is well under the token budget
Review-minutes: 10
Unattended: ready
Lane: local-dev
Filed: 2026-12-06
Epic: shift-reliability
Phase: 1b
Blocked-by: draft/feature/pyautobrain/shift_reliability_p1a_branchless_rows_hold_nothing.md (same batch-conductor files; ship 1a first)

Source: shift 2026-12-06-pm (PyAutoMind#619, record `batches/2026-12-06-pm.md`); epic ledger `draft/feature/pyautobrain/shift_reliability_epic.md` (incident numbers below are the ledger's). Filed 2026-12-06 with human approval ("file as epic and then do them in auto mode").

## Background

Incident 4: queue.md #1
(`draft/bug/autofit/blas_thread_oversubscription_multiprocess_searches.md`,
judge tier) was rejected as "outside the brief's scoped backlog", because
`brief --new` scopes the dip to `tiers: notify, glance` plus queued epics.
The human's top-ranked task was never considered.

Incident 12: the token budget was raised to 10M, but the shift closed with about
2M spent because nothing startable was left; nothing forecast that at launch.

## Task

1. `brief --new` (`@PyAutoBrain/agents/conductors/batch/_brief.py`) puts
   every queued standalone prompt in scope whatever its tier, still respecting
   `Autonomy: human-required`, `Unattended: never`, `Blocked-by:`, Witness
   and lane gates.
2. `brief --check` prints every queue.md entry's fate: taken, or the reason it
   is not and a one-line fix (e.g. "add lane wsl-data", "clear Blocked-by X").
3. `brief --check` forecasts startable work (estimated tokens of the members
   it could start, after holds and gates) against `token-budget` and warns
   "likely to close early" when it falls well short; reuse existing token
   estimates rather than inventing a new model.
4. Tests as in the witness; batch AGENTS.md updated.
