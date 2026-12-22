# Heart publishes stable reason ids and a verdict history

Type: feature
Target: pyautoheart
Repos:
- PyAutoHeart
Autonomy: supervised
Consequence: judge
Unattended: never
Priority: high
Difficulty: medium
Epic: heart-recovery
Phase: 2
Issued: 2026-12-22
Witness: every existing test state gives an identical verdict, score and reason text before and after; two readings of one failure with different counts or ages give the same id; a replayed RED, RED, GREEN sequence writes one opening and one closing transition

Phase 2 of the Homeostasis Recovery epic. Read "Approved plan (2026-12-22)" in `draft/feature/pyautobrain/heart_recovery_epic.md` first. The human merges.

Additive only. Heart already keys each reason inside `heart/readiness.py` and discards the key. Publish `reasons_detail` (id, key, repo, workflow, severity, text, run URL, evidence time, first seen) in the verdict and `board.json`, and append a committed transition log from `heart-health.yml`, which is already the single writer of `timings/`. History not recorded now cannot be recovered.

Section 7 of the plan (autonomy policy) is not approved: change no permission, acknowledgement rule, RED override or release gate.
