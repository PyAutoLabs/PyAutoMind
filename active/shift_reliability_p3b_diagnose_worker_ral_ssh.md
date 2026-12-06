# Shift reliability 3b (diagnosis): why watcher-started shift workers fail SSH auth to RAL

Type: research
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
Witness: a written diagnosis posted to the issue, with a reproduction transcript from a real watcher-started `claude --bg` worker showing the auth failure (`ssh -v -o BatchMode=yes euclid_jump true`), the same command from the human's shell for comparison, the cause (or the narrowed candidates with evidence), and the options with their trade-offs; no code, credential, SSH config or worker env changed
Review-minutes: 5
Unattended: ready
Lane: local-dev
Filed: 2026-12-06
Issued: 2026-12-06
Epic: shift-reliability
Phase: 3b

Source: shift 2026-12-06-pm (PyAutoMind#619, record `batches/2026-12-06-pm.md`); epic ledger `draft/feature/pyautobrain/shift_reliability_epic.md` (incident numbers below are the ledger's). Filed 2026-12-06 with human approval ("file as epic and then do them in auto mode"); revised 2026-12-06 after adversarial review and the human's rulings R1–R4 (recorded in the ledger). Runs via `--auto` `/start_dev` from a chat session, not via a shift: PyAutoBrain is an organ a shift never edits (`self_organ_why`).

## Background

Incident 8: results_library_p5c (Q49) parked because shift workers could not
reach RAL (`euclid_jump`), although the human's laptop has access. The
record shows "Permission denied … Too many authentication failures"
(`batches/2026-12-06-pm.md` ~227), not a refused connection. `worker_env`
(`@PyAutoBrain/agents/conductors/batch/_orchestrator.py` ~580) copies
`os.environ` whole, so the earlier "worker_env drops the SSH agent" guess is
unlikely; the cause is open (for example, too many keys offered by an agent
before the right one).

Read Mind `policy/hpc_ral.md` first (SSH aliases, `PYAUTO_HPC_BASE`). No
`sbatch`, and never the `gpu` partition: this is a reachability diagnosis,
not a job.

## Ruling R3 (human, 2026-12-06)

"Diagnose only". The launch probe (`agents/conductors/batch/_ral.py`) stays a
warning (AUTONOMY.md RAL probe ruling, 2026-11-22).

## Task

1. Reproduce the failure from a real watcher-started `claude --bg` worker,
   not a simulated env. Capture `ssh -v` output from the worker and from the
   human's shell.
2. Diagnose the difference and write findings plus options to the issue.
3. Change no credentials, no SSH config, no worker env and no probe
   behaviour. Any fix is a separate prompt the human rules on.
