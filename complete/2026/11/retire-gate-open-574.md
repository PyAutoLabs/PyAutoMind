## Outcome (2026-11-29, merged by human /prm)

- Status: complete (merged)
- PR: https://github.com/PyAutoLabs/PyAutoBrain/pull/761 (merge 5f5bd9c7f008c315d2851d8e301814ca07d9101f)
- Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/757 (closed)
- Shipped: the `gate-open: PyAutoBrain#574` requirement is retired. A live brief needs `--live` plus `merge-cap:` above 0; every merge guard unchanged. Old briefs with the line still parse; `--gate-open` is a no-op. `/add` no longer refuses a generated prompt.
- Human decision 2026-11-29 ("No, keep them separate"): generated drafts (`Source-key:`) are dipped only by maintenance shifts (a brief with a `maintenance:` block); a dev shift runs one only when it names it in `tasks:` or the human `/add`s it (`_brief.is_maintenance`, `DEV_SHIFT_GENERATED_REASON`).
- Homeostasis board: Next and intro text no longer say "once the M3 gate opens".
- Docs: AUTONOMY retirement note under the grant's `gate-open:` paragraph; batch AGENTS.md; skills/batch/batch.md; board/AGENTS.md.
- Validation: suite 2899 passed (CI 2/2 green); combined with #759 on main before merge: 2844 passed.
- Known limit: a dev shift that rejects a resumed generated prompt does not move its answer to `deferred`.

## Original prompt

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
