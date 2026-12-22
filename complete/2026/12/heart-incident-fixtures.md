Eight real Heart RED incidents as replay fixtures, with the answer for each. Phase 1 of the `heart-recovery` epic. Merged on the human's "Merge it", 2026-12-22.

- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/924
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/922

## What shipped
- `tests/fixtures/heart_incidents/`: evidence, known repairs, what followed, the answer and a pinned second record, for hi02, hi09, hi12, hi13, hi15, hi16, hi17 and hi18, with the taxonomy in its README.
- `tests/test_heart_incident_fixtures.py`: completeness, sources, and that the evidence does not hold the answer. No runtime code.

## Verification
- CI green (3 of 3). The full suite passed one commit before the head: 4,790 passed.
- Independent review could not refute any cause. It found hindsight in the evidence, which was removed, and gaps in the tests, which were closed; the last commit was not re-reviewed.

## For the next phases
- The 2026-11-26 RED had five causes. The later 2026-12-21 RED gave two reasons.
- hi15 and hi16 cannot be fully diagnosed from the evidence alone: an honest result is probable or unknown.
- Never show hi17 and hi18 to one diagnosis: hi18's window holds the titles of hi17's fixes.
- No fixture covers a human-only failure.
- The full evidence is only in `Science/scratch/heart_recovery_2026-12-22/evidence/` on the laptop.

## Original prompt

# Heart incidents: replay fixtures from real REDs

Type: feature
Target: pyautobrain
Repos:
- PyAutoBrain
Autonomy: supervised
Consequence: judge
Unattended: never
Priority: high
Difficulty: small
Epic: heart-recovery
Phase: 1
Issued: 2026-12-22
Witness: a test loads all 8 fixtures and checks each names its source run and its expected class, cause and owner

Phase 1 of the Homeostasis Recovery epic. Read "Approved plan (2026-12-22)" in `draft/feature/pyautobrain/heart_recovery_epic.md` first. The human merges.

Save trimmed evidence for incidents 17, 16, 18, 15, 9, 13, 12 and 2 of the survey (runs: Release Integrate 50714107706, 50431550999, 50899300935, 49297890372, 45805219063; Workspace Smoke 50778088927; PyAutoFit 48783577293; the reasons in batches/2026-12-10-pm.md; PyAutoHeart#258) as test fixtures, with the taxonomy.

**Evidence saved 2026-12-22:** the CI artifacts, logs, Heart's 174 validation reports, issue text and shift records are copied to `Science/scratch/heart_recovery_2026-12-22/evidence/` on the laptop (read its `README.md`). There is no expiry deadline any more, but the copy is not in git: commit the trimmed fixtures from it.

Section 7 of the plan (autonomy policy) is not approved: change no permission, acknowledgement rule, RED override or release gate.
