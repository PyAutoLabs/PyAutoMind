Shift-reliability epic phase 4a (ruling R8, "4a yes it may do that"): `batch brief --new` drafts `expected-effects:` lines carrying a `[draft]` marker, and the leg-4 matcher refuses a line until the human removes the marker. Merged 2026-12-07 via human /prm ("Merge 818"; PyAutoBrain#818, d3567da55e, ci-verdict GREEN; issue PyAutoBrain#816 closed).

## What shipped
- **PyAutoBrain#818**: `_brief` gains `EXPECTED_EFFECTS_DRAFT_MARKER`, `draft_effect_line`, `is_drafted`, `expected_effects`, `leg4_licence` (the leg-4 matcher) and `drafted_effects_warnings`; `check()` warns on each still-drafted line. `_batch.drafted_effects` drafts one marked line per member that merges into a library (none for workspace-only or organ-only members); `new_brief` writes the block before `brief:`. New `batch brief --leg4 MEMBER --record FILE` exits 0 on a confirmed line, 1 on none.
- `AUTONOMY.md` leg 4 now says a drafted line is not a licence; only the human's removal of the marker makes it one. `worker_template.md` and `skills/batch/batch.md` point at the marker and `--leg4`.
- **Mind half**: the same doctrine sentence in `batches/AGENTS.md`, pushed straight to Mind main as ledger-only (6d4c60f89).
- Tests: new `tests/test_batch_expected_effects_draft.py` (7, synthetic repo names); full suite 3404 passed, 1 skipped. Gates at ship: tests, tenant firewall OK, Heart dev GREEN.

## Notes
- Consequence: judge, so no shadow row.
- Unblocks phase 4b (`shift_reliability_p4b_worktree_remove_regenerable_allowlist.md`), whose `Blocked-by:` line is removed in this close-out.

## Original prompt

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
Status: active
Consequence: judge
Gate: the human's doctrine edit — AUTONOMY.md (~446, leg 4 "does not get to write its own licence") and Mind `batches/AGENTS.md` (~150) must say whether and how a drafted expected-effects line may exist before any dev starts
Gate-cleared: 2026-12-07 — R8 (epic ledger)
Witness: `pytest tests/` in PyAutoBrain with new cases — `batch brief --new` writes a drafted `expected-effects:` line carrying a draft marker for each planned member that merges into a library, and none for workspace-only members; the leg-4 matcher refuses a member whose line still carries the draft marker and accepts it once the marker is removed by the human's confirmation
Review-minutes: 10
Unattended: ready
Lane: local-dev
Filed: 2026-12-06
Issued: 2026-12-07
Epic: shift-reliability
Phase: 4a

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
