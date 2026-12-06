Diagnosis delivered (shift-reliability phase 3b, human ruling R3 "Diagnose only"); no code, credential or config change. Closed out by the human's ruling in chat 2026-12-06 ("Close out p3b") so its PyAutoBrain row stops blocking phase 1b. PyAutoBrain#798 stays OPEN for the human's choice of fix.

## Finding
Watcher-started shift workers start with no `SSH_AUTH_SOCK`: the agent comes from keychain in `.bashrc`, which runs only in interactive shells; the systemd user service env carries no socket and the `claude --bg` daemon spares inherit it. `id_rsa` has a passphrase, so ssh cannot use it without the agent. The ProxyJump inner ssh does not inherit `BatchMode`, so the jump hop tries empty passwords and the server disconnects with "Too many authentication failures" (not a key-count problem: `IdentitiesOnly yes` is set). `_ral.probe` passes falsely because it runs in the launch chat's env, not the worker's.

Reproduced with a worker-shaped `systemd-run --user --scope` launch plus a control; not yet from a real watcher-started worker (witness partly met).

## Options (on the issue, each a separate prompt once ruled)
1. Pass the agent socket through `shift_env`.
2. Give the agent a stable socket path.
3. `IdentityAgent` in the SSH config.
4. `BatchMode` on the jump host.
5. Probe from the worker env.
6. A restricted, passphrase-free key.

Diagnosis comment: https://github.com/PyAutoLabs/PyAutoBrain/issues/798#issuecomment-7460699802

## Original prompt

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
