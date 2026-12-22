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
