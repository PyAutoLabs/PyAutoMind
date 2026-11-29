# Retire or rename the gate-open: PyAutoBrain#574 line in live maintenance briefs

Type: refactor
Target: PyAutoBrain
Repos:
- PyAutoBrain
Difficulty: small
Autonomy: supervised
Priority: normal
Status: active
Issued: 2026-11-29
Filed: 2026-11-29
Epic: autonomous-orchestrators
Consequence: judge
Witness: a live maintenance brief no longer needs `gate-open: PyAutoBrain#574` to pass `brief --check` (or needs a renamed key whose value is not a closed issue); `batch brief --new --maintenance --live` writes the new form; old briefs carrying the line still parse; tests updated
Review-minutes: 10
Lane: any
Unattended: never

Filed from the 4c pilot close-out write-up (PyAutoBrain#574, 2026-11-29; doctrine PR PyAutoBrain#755; ledger `batches/pilot/pilot.md`).

The M3 stage-2 gate was granted on 2026-11-29 (AUTONOMY.md "Stage-2 unattended `glance` granted — 2026-11-29"). The code still requires `gate-open: PyAutoBrain#574` in a live maintenance brief's `maintenance:` block (`agents/conductors/batch/_brief.py`, `MAINTENANCE_GATE`; `_batch.py` `--gate-open`). The doctrine keeps it for now as the human's word for each live shift, but it names a closed issue.

Options for the human: (a) drop the key, since `merge-cap:` above 0 is already the human's per-shift word; (b) rename it (for example `live-maintenance: yes`) so it no longer points at #574. Update the batch `AGENTS.md`, the AUTONOMY section's `gate-open:` paragraph and the tests.
