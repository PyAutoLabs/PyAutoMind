# Experiment record

`experiments.jsonl` holds one JSON line per Adaptation experiment, keyed by
`id`. A shift's close writes it through the one Mind writer, and a session outside a
shift adds its own row with `pyauto-brain adaptation record` (slot `<day>-solo`);
nobody edits it by hand. The code and the field checks are PyAutoBrain
`agents/physiology/_experiments.py`.

- `kind: experiment`, id `<slot>/<step>`: one campaign step a worker ran. It is
  counted once, under the programme that owns it (`programme`); another
  programme that used it is named in `also_used_by`.
- `kind: nothing-ran`, id `<slot>/<programme>`: the brief named campaigns of that
  programme and none of their steps ran. `reason` says why. A shift has one per
  quiet programme (`/adaptation` when no board says whose campaign it is).
  Ignore this row when the same slot and programme also has an experiment row:
  the step ran after all. `_experiments.current` does that for you.
- A shift without an Adaptation block has no row.

**Unknown is null**, never 0. An empty list means none known. `measured` says
which figures were measured, estimated or unknown.

**`proposed_outcome` and `finding` are the worker's proposal.** Only `ruling`
decides, and only `pyauto-brain adaptation rule`, or `pyauto-brain autonomic rule` after a cloud
shift, records it, in the human's words.
`adaptation withdraw` of a verdict clears it.

**Escape every text field you render.** `finding`, `machine`, `question`, `reason`,
`notes` and `ruling` are free text, some of it a worker's, and may hold `<`, `>` or
Markdown ("p < 0.05" is a fair finding). Links are checked (no `..` segment, quote,
bracket, backtick or backslash), but escape them too.

`changes` and `also_used_by` are empty for now: later phases fill them. A link list
only grows.

A result that arrives after the shift closes amends its row, so a figure here
can be later than the same figure in the batch record. For 2026-12-21-am the
record's digest says 65,292 tokens, read while the worker was still running; the
final count is 85,291.

List or check it with `pyauto-brain adaptation experiments [--check]`.

The two 2026-12-21 rows were backfilled on 2026-12-22 from the saved slot
directories. The am row's `finding`, `machine` and second evidence link come from
autofit_inference#25 and its `judged.md`. The pm shift did not save its reason: it
was reconstructed by replaying that day's planner over the saved slot (all 50 ticks
gave the same answer).
