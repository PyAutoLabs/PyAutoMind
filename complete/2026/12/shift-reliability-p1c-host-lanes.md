Shift-reliability epic phase 1c: `batch brief --new` includes every lane the host has. Merged 2026-12-06 via human /prm (PyAutoBrain#802, 16afc71f92; issue PyAutoBrain#801 closed).

## What shipped
- **PyAutoBrain#802**: `brief --new` writes `any local-dev ral`, plus `wsl-data` on WSL with the Windows data mount, plus `gpu` only when `nvidia-smi -L` lists a GPU (`host_lanes`). `ral` stays in by default; `ral-allowance:` is written only beside a granted `ral`.
- `--lanes "<lanes>"` writes exactly those lanes; an unknown lane is a usage error. `--new` prints the lanes and their source on stderr; the same lanes feed the queue fates and the keep-Heart-green lane.
- `brief --check` notes the brief's `lanes:`; a queued epic whose next phase is refused for its lane gets the fix `add lane <lane> to the brief's lanes:` (`admit_lanes`).
- `PYAUTO_HOST_PROBE=off` skips the probes; `tests/conftest.py` sets it so the suite is host-independent.
- Tests: new `tests/test_brief_host_lanes.py` (8); full suite 3338 passed, 1 skipped. Gates at ship: tests, smoke, review CLEAN, Heart dev GREEN.

## Notes
- Laptop shifts now get the `gpu` lane automatically along with `wsl-data`; the human merged it knowing this (flagged in the PR's "Decided and flagged").
- Consequence: judge, so no shadow row.
- Next in the Brain chain: phase 1d (`shift_reliability_p1d_fresh_brief_after_early_close.md`).

## Original prompt

# Shift reliability 1c: brief --new includes every lane the host has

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
Witness: `pytest tests/` in PyAutoBrain with new cases — on a host detected as the laptop (WSL with the data mounts), `batch brief --new` writes lanes including `wsl-data` and a queued epic whose phases are `Lane: wsl-data` yields a member; on a host without WSL data the lanes stay `any local-dev ral`; an explicit `--lanes` still overrides
Review-minutes: 5
Unattended: ready
Lane: local-dev
Filed: 2026-12-06
Issued: 2026-12-06
Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/801
Epic: shift-reliability
Phase: 1c
Blocked-by: draft/feature/pyautobrain/shift_reliability_p1b_queue_coverage_and_forecast.md (same batch-conductor files; ship 1b first)

Source: shift 2026-12-06-pm (PyAutoMind#619, record `batches/2026-12-06-pm.md`); epic ledger `draft/feature/pyautobrain/shift_reliability_epic.md` (incident numbers below are the ledger's). Filed 2026-12-06 with human approval ("file as epic and then do them in auto mode"); revised 2026-12-06 after adversarial review and the human's rulings R1–R4 (recorded in the ledger). Runs via `--auto` `/start_dev` from a chat session, not via a shift: PyAutoBrain is an organ a shift never edits (`self_organ_why`).

## Background

Incident 5: queued epics #10/#11 were skipped on 2026-12-06-pm because their
phases are `Lane: wsl-data`, and `brief --new` defaults lanes to
`any local-dev ral` even on the laptop, which has the data.

## Task

1. `brief --new` derives the default lanes from what the host actually has
   (reuse any existing host/lane detection in the batch conductor or
   `bin/lane_backfill.py`; `gpu` only if a GPU is visible). Keep `ral` in
   the default as today: the RAL launch probe already exists
   (`agents/conductors/batch/_ral.py`) and stays a warning (AUTONOMY.md RAL
   probe ruling, 2026-11-22). Do not wait on phase 3b, which is now a
   diagnosis only.
2. `brief --check` names the lanes and, per skipped queued member, the lane
   that would admit it (ties into 1b's fate lines).
3. Tests as in the witness.
