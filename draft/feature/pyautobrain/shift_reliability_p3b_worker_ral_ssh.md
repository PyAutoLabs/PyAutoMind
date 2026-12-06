# Shift reliability 3b: shift workers can reach RAL, and brief --check proves it at launch

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
Themes:
- hpc-gpu
- mind-workflow
Difficulty: small
Autonomy: safe
Priority: high
Status: draft
Consequence: judge
Witness: `ssh -o BatchMode=yes euclid_jump true` run under the environment `worker_env` builds exits 0 on the laptop; `pytest tests/` in PyAutoBrain shows `batch brief --check` runs that probe when lanes include `ral` and refuses with a clear message when it fails (stubbed), and skips it when `ral` is not a lane
Review-minutes: 5
Unattended: ready
Lane: local-dev
Filed: 2026-12-06
Epic: shift-reliability
Phase: 3b
Blocked-by: draft/feature/pyautobrain/shift_reliability_p3a_navigator_regeneration.md (same batch-conductor files; ship 3a first)

Source: shift 2026-12-06-pm (PyAutoMind#619, record `batches/2026-12-06-pm.md`); epic ledger `draft/feature/pyautobrain/shift_reliability_epic.md` (incident numbers below are the ledger's). Filed 2026-12-06 with human approval ("file as epic and then do them in auto mode").

## Background

Incident 8: results_library_p5c (Q49) parked because shift workers got
"ssh refused" to RAL (`euclid_jump`), although the human's laptop has access.
The working hypothesis, unverified, is that `worker_env` in
`@PyAutoBrain/agents/conductors/batch/_orchestrator.py` drops the SSH agent
socket and/or config (`SSH_AUTH_SOCK`, `HOME`/`~/.ssh`). Nothing checked
RAL reachability at launch.

Read Mind `policy/hpc_ral.md` first (SSH aliases, `PYAUTO_HPC_BASE`, partition rules).

## Task

1. Verify the hypothesis first (compare `ssh -v` under the worker env with
   the human's shell); fix `worker_env` to carry what SSH needs, and no more.
2. `brief --check` runs a BatchMode `ssh euclid_jump true` from the worker
   env when lanes include `ral`, and refuses on failure with the fix to try.
3. Tests as in the witness; batch AGENTS.md notes the probe.
