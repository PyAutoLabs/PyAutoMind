# Shift reliability 4a: brief --new drafts expected-effects that leg 4 refuses until the human confirms

Type: feature
Target: PyAutoBrain
Repos:
- PyAutoBrain
Themes:
- mind-workflow
Difficulty: medium
Autonomy: human-required
Priority: normal
Status: draft
Consequence: judge
Gate: the human's doctrine edit — AUTONOMY.md (~446, leg 4 "does not get to write its own licence") and Mind `batches/AGENTS.md` (~150) must say whether and how a drafted expected-effects line may exist before any dev starts
Witness: `pytest tests/` in PyAutoBrain with new cases — `batch brief --new` writes a drafted `expected-effects:` line carrying a draft marker for each planned member that merges into a library, and none for workspace-only members; the leg-4 matcher refuses a member whose line still carries the draft marker and accepts it once the marker is removed by the human's confirmation
Review-minutes: 10
Unattended: ready
Lane: local-dev
Filed: 2026-12-06
Epic: shift-reliability
Phase: 4a
Blocked-by: draft/feature/pyautobrain/shift_reliability_p3a_navigator_regeneration.md (same batch-conductor files; ship 3a first)

Source: shift 2026-12-06-pm (PyAutoMind#619, record `batches/2026-12-06-pm.md`); epic ledger `draft/feature/pyautobrain/shift_reliability_epic.md` (incident numbers below are the ledger's). Filed 2026-12-06 with human approval ("file as epic and then do them in auto mode"); revised 2026-12-06 after adversarial review and the human's rulings R1–R4 (recorded in the ledger). Runs via `--auto` `/start_dev` from a chat session, not via a shift: PyAutoBrain is an organ a shift never edits (`self_organ_why`).

## Background

Incident 10: the 2026-12-06-pm session drafted `expected-effects:` lines by
hand. Expected-effects are the leg-4 licence of the ship gate: AUTONOMY.md
(~446) says the agent "does not get to write its own licence", and Mind
`batches/AGENTS.md` (~150) says the human writes them. A draft is only safe
if leg 4 cannot use it until the human confirms it.

## Task (after the Gate clears)

1. `brief --new` (`_brief.py`) drafts `expected-effects:` for each planned
   member that merges into a library, from its prompt's Witness and target,
   each line carrying an explicit draft marker.
2. The leg-4 matcher refuses any line with the draft marker. Only the human
   removes it; the human stays the writer of record.
3. Apply the doctrine edit the human rules on; do not draft it here.
4. Tests as in the witness.
