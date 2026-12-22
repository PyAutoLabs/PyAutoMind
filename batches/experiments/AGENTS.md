# Experiment record

`experiments.jsonl` holds one JSON line per Adaptation experiment, keyed by
`id`. A shift's close writes it through the one Mind writer; nobody edits it by
hand. The code and the field checks are PyAutoBrain
`agents/physiology/_experiments.py`.

- `kind: experiment`, id `<slot>/<step>`: one campaign step a worker ran. It is
  counted once, under the programme that owns it (`programme`); another
  programme that used it is named in `also_used_by`.
- `kind: nothing-ran`, id `<slot>/<programme>`: the brief named campaigns of that
  programme and none of their steps ran. `reason` says why. A shift has one per
  quiet programme (`/adaptation` when no board says whose campaign it is).
- A shift without an Adaptation block has no row.

**Unknown is null**, never 0. An empty list means none known. `measured` says
which figures were measured, estimated or unknown.

**`proposed_outcome` and `finding` are the worker's proposal.** Only `ruling`
decides, and only `pyauto-brain adaptation rule` records it, in the human's words.
`adaptation withdraw` of a verdict clears it.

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
