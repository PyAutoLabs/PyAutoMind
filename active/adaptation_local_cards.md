# Cards for small local experiments

Type: feature
Target: pyautobrain
Repos:
- PyAutoPulse
- PyAutoInsight
- PyAutoBrain
Autonomy: supervised
Consequence: judge
Unattended: never
Difficulty: medium
Issue: https://github.com/PyAutoLabs/PyAutoBrain/issues/929
Epic: adaptation-pulse-insight
Phase: 4
Witness: a card can state no RAL, its time, memory and evaluation limits and how many runs are enough; every existing card still validates

Phase 4 of [Adaptation](../draft/feature/pyautobrain/adaptation_pulse_insight_epic.md). Read "Plan (2026-12-22)" there first. The human merges.

Cards cannot describe a small local run today: `partition` must be `ral` or `gpu` even with zero packets, and unknown fields are refused. The check exists three times: `pulse/card.py`, `insight/card.py` and `agents/physiology/process_adaptation.py`. Change all three together.

- Add: no remote compute, wall time, memory, threads, evaluations, compile cost, dataset, and an optional small variant of a larger experiment.
- Require the number of runs that would settle the question, and why. The first campaign judged 22 of 30 runs; by the audit's calculation a real fall from 63% to 40% would still have read as consistent about 55% of the time.
- Add a step type that reviews existing results without running anything.
- Let a card name evidence it depends on from the other programme. No compulsory coupling.
- Compare a card's compute with the lanes a brief offers, and hold it with a reason when they do not match.

**Order:** can start now.
