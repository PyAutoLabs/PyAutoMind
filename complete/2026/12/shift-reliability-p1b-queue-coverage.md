Shift-reliability epic phase 1b (ruling R1, "Name them in the brief"): the shift brief names queued standalone prompts as tasks and forecasts an early close. Merged 2026-12-06 via human /prm (PyAutoBrain#800, 3853860037; issue PyAutoBrain#799 closed).

## What shipped
- **PyAutoBrain#800**: `batch brief --new` writes every eligible queued standalone prompt into `tasks:` by name, in queue order, before the heart-green picks; it leaves one out with a reason for a `Gate:` line, `Autonomy: human-required`, `Unattended: never`/`needs-slicing`, an unknown `Unattended:` value, an open `Blocked-by:`, and the other startability checks. `_scoped_match` is unchanged, so an older brief keeps its grant.
- `batch brief --check` prints one fate line per queue.md entry (taken, or the reason plus a one-line `fix_for`) and a startable-work forecast against `token-budget:`; under half the budget it warns "likely to close early". `--json` carries `queue_fates` and `forecast`.
- Sizing: an unknown `Unattended:` grades `never`; a `Gate:` line keeps a draft out of `pool_gate`; a `Blocked-by:` naming Mind prompt paths releases once each named prompt's newest `active/` deletion commit also added a `complete/` record (fix 0ffdf00, after review found a substring false-unblock).
- Tests: new `tests/test_brief_queue_coverage.py` (19); full suite 3330 passed. Gates at ship: tests, smoke, review CLEAN on re-review, Heart dev GREEN.

## Notes
- Before merge, commit 382a082 renamed a test-fixture repo to a synthetic name so the CI tenant firewall (`repos_sync.py --check --only "tenant firewall (organ code)"`) passes; future Brain fixtures must use synthetic repo names.
- Consequence: judge, so no shadow row.
- Next in the Brain chain: phase 1c (`shift_reliability_p1c_host_lanes.md`), whose Blocked-by names this prompt.

## Original prompt

# Shift reliability 1b: the brief names queued standalone prompts as tasks and forecasts an early close

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
Themes:
- mind-workflow
Difficulty: medium
Autonomy: safe
Priority: high
Status: active
Consequence: judge
Witness: `pytest tests/` in PyAutoBrain with new cases — with a queue.md fixture whose #1 is a judge-tier standalone prompt (shaped like `draft/bug/autofit/blas_thread_oversubscription_multiprocess_searches.md`), `batch brief --new` writes it into the brief's `tasks:` as a named task; one test per exclusion shows a queued draft is NOT written when it has a `Gate:` line, `Autonomy: human-required`, `Unattended: never`, or an invalid/unknown `Unattended:` value (e.g. `no`, the `adopt_setup_flag_when_revived` shape); an existing brief without the new tasks keeps exactly its current grant under `_scoped_match`; `batch brief --check` prints one fate line per queue.md entry (taken / why not + one-line fix) and a "likely to close early" warning when forecast startable work is well under the token budget
Review-minutes: 10
Unattended: ready
Lane: local-dev
Filed: 2026-12-06
Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/799
Epic: shift-reliability
Phase: 1b
Unblocked 2026-12-06: its gate, phase 1a Brain half, MERGED as PyAutoBrain#797 (record `complete/2026/12/filed-rows-hold-nothing.md`).

Source: shift 2026-12-06-pm (PyAutoMind#619, record `batches/2026-12-06-pm.md`); epic ledger `draft/feature/pyautobrain/shift_reliability_epic.md` (incident numbers below are the ledger's). Filed 2026-12-06 with human approval ("file as epic and then do them in auto mode"); revised 2026-12-06 after adversarial review and the human's rulings R1–R4 (recorded in the ledger). Runs via `--auto` `/start_dev` from a chat session, not via a shift: PyAutoBrain is an organ a shift never edits (`self_organ_why`).

## Background

Incident 4: queue.md #1
(`draft/bug/autofit/blas_thread_oversubscription_multiprocess_searches.md`,
judge tier) was rejected as "outside the brief's scoped backlog", because
`brief --new` scopes the dip to `tiers: notify, glance` plus queued epics.
The human's top-ranked task was never considered.

The same shift also dispatched a draft it should not have:
`adopt_setup_flag_when_revived` had `Unattended: no` and a `Gate:` line
(record `batches/2026-12-06-pm.md` ~136-146). `_sizing.py` (~566) lets an
unknown `Unattended:` value fall back to a dispatchable reading today.

Incident 12: the token budget was raised to 10M, but the shift closed with about
2M spent because nothing startable was left; nothing forecast that at launch.

## Ruling R1 (human, 2026-12-06)

"Name them in the brief". `brief --new` writes queued standalone prompts into
`tasks:` as named tasks. How `_scoped_match` (`_brief.py` ~886) reads
existing briefs does NOT change, so old briefs keep their grant.

## Task

1. `brief --new` (`@PyAutoBrain/agents/conductors/batch/_brief.py`) writes
   every queued standalone prompt into `tasks:` by name, whatever its tier.
   Do not widen the tier dip and do not change `_scoped_match`.
2. Exclude, and name the reason in the fate line: a draft with a `Gate:`
   line; `Autonomy: human-required`; `Unattended: never`; an invalid or
   unknown `Unattended:` value (anything outside the documented set). Open
   `Blocked-by:`, missing Witness and lane gates still apply as today. Fix
   the `_sizing.py` fallback so an unknown `Unattended:` value is not
   dispatchable anywhere, not only in `brief --new`.
3. `brief --check` prints every queue.md entry's fate: taken, or the reason
   it is not and a one-line fix (e.g. "add lane wsl-data", "clear Blocked-by X").
4. `brief --check` forecasts startable work (estimated tokens of the members
   it could start, after holds and gates) against `token-budget` and warns
   "likely to close early" when it falls well short; reuse existing token
   estimates rather than inventing a new model.
5. One test per exclusion, plus the tests in the witness; batch AGENTS.md updated.
