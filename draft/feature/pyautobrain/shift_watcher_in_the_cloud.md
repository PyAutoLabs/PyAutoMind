# Move the shift watcher off the laptop: a cloud-run orchestrator

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
- PyAutoMind
Difficulty: large
Autonomy: human-required
Priority: normal
Status: draft
Filed: 2026-11-06
Epic: autonomous-orchestrators
Consequence: judge
Review-minutes: 30
Unattended: never
Lane: any

Human (2026-11-06): "I want it to run on web server mobile if thats feasible?" Today the watcher is a systemd user timer on the laptop (WSL) spawning `claude --bg` workers there. AUTONOMY.md "The watcher's network surface — 2026-11-03" makes it "opt-in and laptop-only". The weekend of 2026-11-07 runs a **manual** cloud lane instead (the human starts Claude Code web sessions from the phone; kit in `draft/feature/pyautobrain/mobile_shift_operation.md`).

Questions to settle before any build (each is the human's ruling):
1. Where does the tick run: a scheduled cloud routine, GitHub Actions cron, or a small always-on host? Each changes the watcher's network surface (it would need to read Mind from GitHub and start sessions remotely).
2. How does it start a worker: a cloud Claude Code session per task (API or trigger), with no shared filesystem, so leases, `.done` and proof packets move to GitHub (PR body/comments) or Mind ops.
3. What becomes of the one-Mind-writer, the kill switch (`STOP` file) and the token cap when there is no local slot directory.
4. A dated AUTONOMY.md edit widening "laptop-only".

Evidence to gather first: the manual cloud lane's results (does a cloud worker reach a clean PR on organ, Hands and assistant repos; what it cannot do).

## Evidence 2026-12-20 (deferred after this; human: no mobile development for a while)

Gathered on the laptop for the hosting ruling (question 1); per code.claude.com docs read 2026-12-20, not tested:
- **Anthropic cloud sessions as workers: not yet possible.** `claude --cloud "<task>"` is rejected with `-p` (no headless start) and clones the current directory's remote at its branch, with no repo, model, effort or permission flags; `--ref` exists only with `--environment` (self-hosted runners, Team/Enterprise beta). No CLI or API lists cloud sessions or reads their state; `claude agents --json [--all]` covers local sessions only.
- **Scheduled cloud routines as the tick: no.** Minimum interval 1 hour; every run is a full cloud session on subscription usage; on-demand fire API (`/v1/claude_code/routines/<id>/fire`) is research preview with a web-made token. They do suit a nightly single-session mini-shift.
- **GitHub Actions:** cron at best every 5 minutes and best-effort; workers as claude-code-action jobs (API key, or the human's `claude setup-token` OAuth token, which is tied to that person); liveness from Actions run status. Needs all slot state moved behind a state store.
- **Watcher seam (PyAutoBrain survey):** `bin/orchestrator_watch.py` → `_orchestrator.main/watch/tick` (~7.1k lines; batch conductor ~27k). About 25 local state items under `.orchestrator/<slot>/` (leases, `.done`, `.closeout`, STOP, counters, events, Mind op ledger, status/digest, attention records) read and written with scattered `Path` calls, no state-store abstraction. Spawners are duck-typed (`FakeSpawner`, `RealSpawner`, `CodexSpawner`, `default_spawner`); liveness is `AgentsView` over `claude agents --json --all`; GitHub through `gh` with the `pyautolabs-watcher` App token.
- **Correction from inside a cloud session (M4.1, 2026-12-20; observed, not tested).** "No CLI or API lists cloud sessions or reads their state" holds for the laptop CLI. A Claude Code cloud session, however, is given tools to create a cloud session (repo, branch, model, effort, permission mode and prompt), list sessions, read a session's status and transcript events, message a session, and archive it, plus scheduled tasks (minimum hourly).
  None of them was called; the shift ran its workers as in-session subagents instead (digest PyAutoMind#644). If they behave as described, a cloud session could itself be the watcher that starts worker sessions. That is an option to add to the hosting ruling, after a bounded test.

Options laid out for the human (no ruling yet): laptop hardened as host (stopgap); **always-on host (VPS) running the existing watcher unchanged — recommended**, setup script plus a dated AUTONOMY amendment ("laptop-only" → "one always-on watcher host the human owns", same network surface); manual cloud lane; GitHub Actions (large); wait for a cloud-session API. With the host option, questions 2 and 3 resolve to "as today" (`claude --bg` workers, local slot dir). M4.1 evidence from the 2026-12-20 phone Growth mini-shift (its PyAutoMind digest issue) should be read before ruling.

**2026-12-30: partly settled.** PyAutoLabs/PyAutoBrain#983 lets one cloud chat which a person starts supervise a whole shift, with in-session subagents as workers (`/shift --cloud`; `AUTONOMY.md`, amendment of 2026-12-30). It does not merge. Still open here: a tick with nobody starting it, and a host for the real watcher.

<!-- filed by hand 2026-11-06; headers mirror intake's -->
