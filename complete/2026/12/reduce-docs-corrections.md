# Correct stale and contradictory PyAutoReduce docs; maturity status in the frame report

Shipped 2026-12-21 under a human `/prm`: PyAutoReduce#157, then autoreduce_workspace#38. Issue: PyAutoReduce#156.

- All seven items in the issue are corrected. No status, date or ruling in the maturity record changed; three F160W notes were reworded.
- `frames/reduction.md` now shows the maturity row for the exposures (code change, tested).
- The legacy coordinate rule was settled with a one-pixel image: `(x, -y)` when both files load `native`, `(-x, -y)` when the north-up file loads by default.
- Evidence: library suite in three parts, with its one failure fixed and the affected files re-run; the workspace's offline CI scripts pass. Four ACS, UVIS and JWST scripts that need downloads were compiled, not run.
- Heart read STALE because it does not poll either repo; the human approved the PRs in chat.
- Follow-up done 2026-12-21: autoreduce_assistant#2 corrected the one skill sentence that this change made wrong.

## Original prompt

# Correct stale and contradictory PyAutoReduce docs; maturity status in the frame report

Type: docs
Target: PyAutoReduce
Repos:
- PyAutoReduce
- autoreduce_workspace
Themes:
- reduce
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: each of the seven items is corrected, the generated maturity tables pass their check, and frames/reduction.md shows the exposures row.
Review-minutes: 10
Unattended: ready
Lane: any

Found while building autoreduce_assistant (PyAutoBrain#895). The seven items, with the plan the human approved on 2026-12-21, are in PyAutoReduce#156. No status, date or ruling in the maturity record changes.
