# Maintenance writer: one task per root cause, caps from review-minutes-actual

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
Difficulty: medium
Autonomy: supervised
Priority: high
Status: formalised
Filed: 2026-12-10
Consequence: judge
Witness: a maintenance-writer test fed the 2026-12-10-pm findings (151 read) files one task for the four `ci:` keys whose failing run shows "Found 0 artifact(s)" (PyAutoEyes, PyAutoInsight, PyAutoMemory, PyAutoBrain), links it to the open draft `draft/bug/pyautomemory/pages_dashboard_deploy_artifact_race_retry.md` instead of filing a new one, and names other findings in the three freed slots; and `batch maintain` (or the brief check) prints, per tier, the forecast and the measured review minutes of the last five reviewed shifts with the cap those numbers would support, changing no cap itself
Review-minutes: 15
Unattended: never
Lane: any

Source: the review of shifts 2026-12-08-pm and 2026-12-10-pm, section 6 change 2
(`Science/scratch/shift_review_2026-12-10/review.md` on the laptop; shift issue
PyAutoMind#633). Filed at the human's request, 2026-12-10.

`Unattended: never` because this is the shift's own writer (organ rule).

## Why

Homeostasis started 7 tasks from 151 findings on 2026-12-10-pm
(`batches/2026-12-10-pm.md:84`). Two things kept that number low.

**The same bug took four of the seven slots.** The red CI on PyAutoEyes,
PyAutoInsight and PyAutoMemory, and the Brain Board fix (PyAutoBrain#851), are one
race: `deploy-pages` reports "Found 0 artifact(s)" just after the upload. The
writer files one task per `Source-key:`, so one cause in four repos is four tasks.

- Three of the four ended as a verdict with no fix. PyAutoInsight is still red,
  and PyAutoMemory went red again within minutes of its verdict.
- The cause already has a draft, filed 2026-11-28 and widened on 11-29:
  `draft/bug/pyautomemory/pages_dashboard_deploy_artifact_race_retry.md`. It is
  `Unattended: never`, so no shift can do it. Shifts on 11-28, 11-29 and 12-10
  each spent slots finding it again.

**The caps come from a review forecast that is too high.** 139 of the 143 skipped
findings read "deferred — judge cap 3 reached; next run"
(`batches/2026-12-10-pm.md:112-256`). The caps (`glance 5`, `judge 3`) were set
on 2026-11-29 to keep review inside 45 minutes (`AUTONOMY.md`, "`judge`
maintenance tasks may start"). The one measured number since says review is much
cheaper: 2026-12-08-pm forecast 61 minutes and took 20
(`batches/2026-12-08-pm.md:7`, `:313`). On 12-10 the human merged all five PRs
inside one minute. Three of them were 12 lines or fewer.

## What

1. **Group by root cause before the caps apply.** Findings that share a cause
   become one task: at least the same failure signature in the failing step of a
   `ci:` key (the "Found 0 artifact(s)" case), and the same warning text for
   `noise:` keys across repos. The task lists every key it covers and closes them
   together.
2. **A cause with an open draft is linked, not filed again.** When a grouped
   cause matches an open draft (by `Source-key:` or the signature recorded in it),
   the writer adds the new keys to that draft and reports "known cause, waits for
   `<draft>`". It spends no slot, and the digest says how many shifts have now
   met it.
3. **Report the caps the measured numbers support.** From each reviewed record's
   `review-minutes-forecast` and `review-minutes-actual`, print the per-task
   review cost by tier and the cap that fits the brief's `review-minutes:`. This
   is a report. Changing `glance 5, judge 3` is the human's dated ruling.
4. **A verdict-only CI task is cheap but not free** (63k to 85k tokens each on
   12-10). When the last N runs of a key show an intermittent failure the writer
   has seen before, name it once as "intermittent, known" and file nothing.

## Questions for the human before planning

- Is a failure signature enough to call two findings one cause, or should the
  writer only group keys a human has tied together once?
- Do you want the caps to follow the measured review minutes automatically, or
  only to see the number and rule on it?
- `review-minutes-actual` is missing on the 2026-12-10-pm record. The report
  needs it on every reviewed record to mean anything.

## Out of scope

- Fixing the Pages race itself (the 11-28 draft above; an attended task).
- The claims gate and the readiness pass (filed separately the same day).

<!-- formalised by the Intake (Conception) Agent on 2026-12-10 from file:/tmp/claude-1000/-home-jammy-Code-PyAutoLabs/7318131b-b7d4-4524-b41d-0b74e5a68378/scratchpad/prompts/p2.md -->
