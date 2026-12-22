# Cards for small local experiments

Merged [PyAutoPulse #117](https://github.com/PyAutoLabs/PyAutoPulse/pull/117) at c16b1942, [PyAutoInsight #56](https://github.com/PyAutoLabs/PyAutoInsight/pull/56) at ee63a2f2 and [PyAutoBrain #930](https://github.com/PyAutoLabs/PyAutoBrain/pull/930) at 31366dc3 on 2026-12-22, closing [PyAutoBrain #929](https://github.com/PyAutoLabs/PyAutoBrain/issues/929). Phase 4 of the adaptation-pulse-insight epic.

A campaign card can describe a small local experiment (`partition: none`, with limits and how many runs settle the question) or a `kind: review` that runs nothing. Adaptation holds a step its shift cannot run, and `brief --check` says so. Existing cards stay valid. Run with `--auto`; the independent review found 7 problems, all resolved. PyAutoBrain CI was re-run after the two organ PRs merged, so it compared the new cards with both.

Left open:
- `brief --new --campaigns` does not show held steps; `brief --check` does.
- Limits are instructions to the worker until phase 11.
- No new card was written; phases 8 and 9 do that.
- `campaigns.yaml` that is not UTF-8 crashes `brief --check`, as it did before this work.

## Original prompt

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
