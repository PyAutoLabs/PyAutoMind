A maintenance shift files one task per cause. First of two PRs for Phase 9 of the Homeostasis dashboard epic. Merged on the human's "Merge when green", 2026-12-22, CI 3/3 green.

- library-pr: https://github.com/PyAutoLabs/PyAutoBrain/pull/910
- issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/908

## What shipped
- The same `noise:` text in several repos is one prompt in one slot, with a `Source-key:` and a mark per key; it closes only when every key is gone. `_maintain.cause_of` is the one rule, shared with the Homeostasis history.
- A human's `Covers-keys:` header makes a draft the home of a cause: its keys are skipped, the draft is never edited or closed by the writer, and `maintain.json` `causes` counts the shifts that met it. The record (`### Known causes`) and the digest report it.
- The Homeostasis page links a waiting problem to its prompt.

## Verification
- Full suite at 0ad8920: 4610 passed, 2 skipped, 1 clock-tick failure that passed on three reruns. Independent review in three passes, CLEAN at 0ad8920.
- 10 December shift replayed: four Pages failures skipped as one known cause, one warning in five repos in one slot.

## Follow-ups (none filed)
- Two tests fail when the minute ticks between two runs: `test_adaptation_verdict_review_fixes.py::test_the_two_process_write_path_and_printed_lines_match_main` and `test_batch_process_brief_adaptation_only.py::test_other_shapes_compose_byte_identically_to_main`.
- The page can briefly list a covering draft as closable when a covered key's source is unread; the green lane's `pick` mode can pick a covering draft lowered to `glance`.
- Next: the second PR, PyAutoBrain#909 (finished fixes, starvation, shadow order).

## Original prompt

# Maintenance writer: link known causes to their draft, group noise by warning

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
Difficulty: medium
Autonomy: supervised
Priority: high
Status: formalised
Filed: 2026-12-11
Consequence: judge
Witness: a maintenance-writer test fed the 2026-12-10-pm findings (rebuilt from `batches/2026-12-10-pm.md:96-256`) and a copy of the Pages race draft that lists the four `ci:` keys shows those keys skipped as a known cause, no `maint_ci_*` file written for them, the draft left byte-identical and the freed judge slot taken by the next judge finding in rank order; and a second fixture with one `noise:` warning in three repos files one task carrying all three keys
Review-minutes: 15
Unattended: never
Lane: any

Remainder of `maintenance_writer_one_task_per_root_cause.md` (filed 2026-12-10).
Its slice (b), the cap report, shipped 2026-12-11 as PyAutoBrain#855:
`complete/2026/12/maintenance-cap-report.md`. The original prompt, with the
full "Why" and the planning corrections, is folded into that record.

`Unattended: never` because this is the shift's own writer (organ rule).

## What

(a) **A cause with an open draft is linked, not filed again.** A draft names the
keys it covers in a `Covers-keys:` header that a human writes once. The writer
skips those keys as "known cause, waits for `<draft>`", spends no slot and never
edits the draft. It counts in its own state how many shifts have met the cause,
and the digest reports that count. The writer already skips a key that any open
prompt mentions (`match`, `_maintain_write.py:315`); this adds the reason and the
count.

(c) **Group `noise:` keys by warning text.** The same warning text across repos
becomes one task, which lists every key it covers and closes them together. `ci:`
keys carry no failure signature (only conclusion and URL, and the writer reads no
network, `_maintain_write.py:79`), so they are tied to a cause by (a) only.
Optionally: when the last N runs of a key show an intermittent failure the writer
has seen before, name it once as "intermittent, known" and file nothing
(a verdict-only CI task cost 63k to 85k tokens each on 12-10).

## Questions for the human before planning

Answered 2026-12-21 in chat: identical warning text is enough.

- Is a warning's text enough to call two `noise:` findings one cause, or should
  the writer group only keys that a human has tied together once?

## Out of scope

- The cap report (shipped). Changing the caps, which is the human's ruling.
- The claims gate (`shift_claims_gate_release_claims_with_a.md`).
