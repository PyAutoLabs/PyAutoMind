# Check claude attach, the desktop-app session list and Projects at the next live shift

Type: research
Target: PyAutoBrain
Repos:
- PyAutoBrain
Difficulty: small
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-11-29
Epic: autonomous-orchestrators
Consequence: glance
Witness: the next live shift's record (or this prompt's completion record) states, from the human's own check, whether `claude attach <id>` works on a live worker, whether `claude --bg` workers appear in the Claude desktop app's session list, and whether Claude Code Projects is in the UI
Review-minutes: 5
Lane: any
Unattended: never

Filed from the 4c pilot close-out write-up (PyAutoBrain#574, 2026-11-29; doctrine PR PyAutoBrain#755; ledger `batches/pilot/pilot.md`).

4c's first-shift checks were never run and are recorded as "Not checked" (human ruling, 2026-11-29). The watcher observes worker liveness through `claude agents --json --all` (`AgentsView`, `agents/conductors/batch/_orchestrator.py`), which says nothing about the desktop app.

At the next live shift: try `claude attach <id>` on one live worker; look for the `--bg` workers in the desktop app's session list; check whether Claude Code Projects is in the UI. These are the human's checks; the agent only records the answers.
