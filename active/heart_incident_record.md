# Heart incidents: the durable record, identity and lifecycle

Type: feature
Target: pyautobrain
Repos:
- PyAutoBrain
- PyAutoMind
Autonomy: supervised
Consequence: judge
Unattended: never
Priority: high
Difficulty: medium
Epic: heart-recovery
Phase: 3
Issued: 2026-12-22
Witness: 2026-12-21 replays as two incidents and 2026-11-26 as several; the same failure seen on three shifts gives one incident; a verified cause that returns opens a linked new episode

Phase 3 of the Homeostasis Recovery epic. Read "Approved plan (2026-12-22)" in `draft/feature/pyautobrain/heart_recovery_epic.md` first. The human merges.

One row per incident in `batches/incidents/incidents.jsonl`, written with the existing Mind writer's `jsonl-upsert`, and a rendered page beside it. Keyed on cause, never on Heart's sentence. An incident is never an acknowledgement.

Section 7 of the plan (autonomy policy) is not approved: change no permission, acknowledgement rule, RED override or release gate.
