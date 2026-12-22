Heart's reasons carry stable ids and evidence, and the cloud job records the verdict's history. Phase 2 of the `heart-recovery` epic. Merged on the human's "Merge when green", 2026-12-22.

- library-pr: https://github.com/PyAutoLabs/PyAutoHeart/pull/418
- issue: https://github.com/PyAutoLabs/PyAutoHeart/issues/417

## What shipped
- `reasons_detail` and `unobserved` in the verdict and `board.json`: one record per reason with a stable `id`, run URL, wheel version and time, and a `failure_signature` for a failed release validation.
- `heart/verdict_history.py` and `timings/verdicts.jsonl`, written only by `heart-health.yml`: a line per change of verdict, RED ids or their evidence, and at least one a day. `board.json` shows `first_seen` and whether it is exact.
- Verdict, score, sentences, `state.json` and the development ship gate are unchanged.

## Verification
- Full suite 1980 passed. 350 verdicts compared with the old code: no difference.
- Independent review in two passes. The first found that a CI run in progress made a continuing RED look new; fixed and confirmed.
- The first CI run failed the organ firewall (real repo names in two test files); renamed, no exemption added.

## For the next phases
- A RED id that disappears is over only when it is neither `pending` nor `unobserved`.
- An id names the reason, not the cause: compare `failure_signature`. Compound ids (`validation_failed:install,integrate`) change with the set of failed stages.
- Heart's stage report still drops the failure class and the `verify_install` check letter; phase 4 reads the run's artifact.
- The log is cloud-only: laptop checkout reasons are never in it.

## Original prompt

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
