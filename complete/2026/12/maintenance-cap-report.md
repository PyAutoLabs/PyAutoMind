# maintenance-cap-report — `batch calibrate` reports the caps measured review minutes support

Completed 2026-12-11. PyAutoLabs/PyAutoBrain#855 (merge `3d620e8c8`), issue PyAutoLabs/PyAutoBrain#854.

Slice (b) of `maintenance_writer_one_task_per_root_cause.md` only. Slices (a), the known-cause link, and (c), noise grouping and intermittent keys, are re-filed as `draft/feature/pyautobrain/maintenance_writer_known_cause_link_and_noise_grouping.md`.

## What shipped

- `batch calibrate` ends with a report-only block. Over the last five reviewed live shifts it prints, per tier, the tasks, PRs, forecast minutes, measured minutes apportioned by the seed forecast, minutes per task, and the cap that the median brief `review-minutes:` would support by measurement and by seed, beside the current cap.
- `--json` carries it as `cap_report`. No cap, seed or brief changed. Existing output and return code unchanged.
- 9 tests in `tests/test_batch_cap_report.py`; one paragraph in `agents/conductors/batch/AGENTS.md`.

## Witness, on Mind main 2026-12-11

With 2026-12-10-pm's `review-minutes-actual: 5` recorded (human, the same day), the window is 11-30-pm to 12-10-pm and the budget is 45 minutes. Glance costs 0.79 min/task and supports 56 (seed 22, current 5). Judge costs 2.69 min/task and supports 16 (seed 5, current 3). Changing a cap is the human's dated ruling.

## Loose end

The digests' `review-minutes-forecast` counter runs about double the per-task seed sum on 12-06-pm (52 vs 26) and 12-08-pm (61 vs 31). The report lists the gap; nobody has traced its cause.

## Original prompt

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
Issued: 2026-12-11
Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/854
Consequence: judge
Witness: a maintenance-writer test fed the 2026-12-10-pm findings (rebuilt from `batches/2026-12-10-pm.md:96-256`) and a copy of the Pages race draft that lists the four `ci:` keys shows those keys skipped as a known cause, no `maint_ci_*` file written for them, the draft left byte-identical and the freed judge slot taken by the next judge finding in rank order; a second fixture with one `noise:` warning in three repos files one task carrying all three keys; and `batch calibrate` prints, per tier, the forecast and measured review minutes of the last five reviewed shifts with the cap those numbers would support, changing no cap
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
- The cause had a draft from 2026-11-28, widened on 11-29. It was
  `Unattended: never`, so no shift could do it. Shifts on 11-28, 11-29 and 12-10
  each spent slots finding it again. It shipped in an attended session on
  2026-12-10: `complete/2026/12/pages-deploy-retry.md`.

**The caps come from a review forecast that is too high.** 139 of the 143 skipped
findings read "deferred — judge cap 3 reached; next run"
(`batches/2026-12-10-pm.md:112-256`). The caps (`glance 5`, `judge 3`) were set
on 2026-11-29 to keep review inside 45 minutes (`AUTONOMY.md`, "`judge`
maintenance tasks may start"). The one measured number since says review is much
cheaper: 2026-12-08-pm forecast 61 minutes and took 20
(`batches/2026-12-08-pm.md:7`, `:313`). On 12-10 the human merged all five PRs
inside one minute. Three of them were 12 lines or fewer.

## What

1. **Group by root cause before the caps apply.** `noise:` keys with the same
   warning text across repos become one task. It lists every key it covers and
   closes them together. `ci:` keys cannot be grouped on a failure signature
   today: a CI finding carries only the run's conclusion and URL, and the writer
   reads no network (`_maintain_write.py:79`). They are tied to a cause by item 2.
2. **A cause with an open draft is linked, not filed again.** A draft names the
   keys it covers (a `Covers-keys:` header a human writes once). The writer skips
   those keys as "known cause, waits for `<draft>`", spends no slot, never edits
   the draft, and counts in its own state how many shifts have met the cause. The
   digest reports that count. The writer already skips a key that any open prompt
   mentions (`match`, `_maintain_write.py:315`); this adds the reason and the count.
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

## Corrections from planning, 2026-12-10

A read-only planning pass the same evening changed three things in this prompt.

- All 139 deferred findings are judge tier. No glance finding was deferred, so
  freeing glance slots gains nothing. Tying the four Pages keys to their draft
  frees one judge slot and the tokens of three verdict-only workers.
- The four `ci:` keys could have been skipped already, at no cost, had the Pages
  race draft named them. It now does (updated the same day).
- Suggested slices: (a) known cause and the witness test; (b) the cap report,
  read-only, extending `batch calibrate`; (c) `noise:` grouping and intermittent
  keys. Slice (b) is the one with no cheaper substitute.
