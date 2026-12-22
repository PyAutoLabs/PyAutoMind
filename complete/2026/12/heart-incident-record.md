A durable record of Heart incidents: which failure, who owns it, what stage, and when it is really over. Phase 3 of the `heart-recovery` epic. Merged on the human's "Merge it", 2026-12-22.

- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/927
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/923

## What shipped
- `agents/conductors/batch/_incidents.py`: identity from what failed, grouping, stages, episodes, and Mind writer ops for `batches/incidents/`. No live shift calls it.
- `verified` needs a pass of the failed check that started after all evidence against it and contains every recorded fix. `retired` needs a named person and a reason, and is never a recovery.
- `batch incidents [--replay FILE]`, which writes nothing.

## Decision
- 2026-12-21 daytime replays as three incidents, not the two in the witness: the rule that joined all 12 moved pins also joined unrelated numeric failures. Flagged in the PR; accepted by the merge.

## Verification
- CI green (3 of 3). Full suite 5,037 passed; the one failure objects to "heart" in the worktree's folder name.
- Four independent review passes, ending CLEAN: 80,000 random cases against a separately written rule, no false `verified`.

## For the next phases
- Phase 5: observe against fresh main, then commit at once; pass every run it knows of, not only the passing one; give each re-run attempt its own start; read `board.json` or `readiness --json`, never `state.json`, which has no reason ids.
- Always describe the run Heart cites, or the incident may never verify.
- Phase 6: a red workflow that names no check is verified by the workflow passing, even if that run skipped scripts.
- Phase 9 computes 7-day recurrence itself from the dates.

## Original prompt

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
