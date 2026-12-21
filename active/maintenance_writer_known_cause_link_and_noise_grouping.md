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
