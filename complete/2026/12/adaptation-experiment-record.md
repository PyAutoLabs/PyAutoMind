# Record every Adaptation experiment

Merged [PyAutoBrain #928](https://github.com/PyAutoLabs/PyAutoBrain/pull/928) at 919fa7e3 and [PyAutoMind #657](https://github.com/PyAutoLabs/PyAutoMind/pull/657) at c2fa77e4 on 2026-12-22, closing [PyAutoBrain #925](https://github.com/PyAutoLabs/PyAutoBrain/issues/925). Phase 1 of the adaptation-pulse-insight epic.

When a shift closes, each Adaptation experiment gets one row in `batches/experiments/experiments.jsonl`: question, outcome, finding, cost, evidence. A named programme that ran nothing gets a row saying why. The worker proposes the outcome; `adaptation rule` records the human's ruling and `adaptation withdraw` clears it. Both 2026-12-21 shifts were backfilled. Run with `--auto`; the independent review found 8 problems, all resolved, and CI passed.

Found on the way:
- The 2026-12-21-pm shift ran no experiment because a campaign step costs 30 review minutes and named tasks had used 41 to 45 of the 45 allowed. It will recur; the human decides the fix before phase 10.
- `test_the_cards_are_unchanged_without_a_results_site[none]` in PyAutoBrain fails now and then on unchanged main (1 of 15 runs). Not fixed here.
- `changes` and `also_used_by` have no writer yet. Links with brackets, including some DOIs, are refused.

## Original prompt

# Record every Adaptation experiment

Type: feature
Target: pyautobrain
Repos:
- PyAutoBrain
- PyAutoMind
Autonomy: supervised
Consequence: judge
Unattended: never
Difficulty: medium
Epic: adaptation-pulse-insight
Phase: 1
Issued: 2026-12-22
Witness: both past shifts (2026-12-21-am and -pm) are filled in from the saved counters; a shift that runs nothing records why; an unknown value stays unknown

Phase 1 of [Adaptation](../draft/feature/pyautobrain/adaptation_pulse_insight_epic.md). Read "Plan (2026-12-22)" there first. The human merges.

One JSONL in PyAutoMind, one row per experiment, written with the existing `jsonl-upsert` operation of `agents/conductors/batch/_mind_writer.py`. Fields: step id, programme (pulse or insight), research area, question, start and finish, machine, tokens, CPU and GPU time, peak memory, proposed outcome (yes / no / unclear), finding, evidence links, evidence it depends on, the human ruling, and what changed as a result.

- The worker proposes the outcome; only the human's ruling decides it.
- An experiment used by both programmes has one owner and is linked from the other, so it is counted once.
- Results that arrive after a shift closes amend the row. The 2026-12-21-am digest says 65,292 tokens and the later count is 85,291.
- Do not add these fields to cards or verdict indexes: their validators refuse unknown keys.
- **Backfill soon.** Tokens and programme per step for both past shifts exist only in the laptop's `counters.json`.
- Say which numbers were measured and which were estimated.

**Order:** can start now. It adds a small step when a shift closes, so check the open Heart recovery work and PyAutoBrain#918 for overlap first.
