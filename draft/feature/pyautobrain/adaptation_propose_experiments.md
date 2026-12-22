# Propose the next experiments

Type: feature
Target: pyautobrain
Repos:
- PyAutoBrain
- PyAutoPulse
- PyAutoInsight
Autonomy: supervised
Consequence: judge
Unattended: never
Difficulty: large
Epic: adaptation-pulse-insight
Phase: 15
Witness: a ranked list gives each experiment a question, value, cost and reason; it recommends stopping when repeated results stop changing

Phase 15 of [Adaptation](adaptation_pulse_insight_epic.md). Read "Plan (2026-12-22)" there first. The human merges.

Today the human names every campaign and every step gets the same score. Adaptation manages experiments but does not look for them.

- Find gaps from Pulse coverage, planned cells, the Insight sampler candidates, open questions and stale measurements.
- Turn each into a bounded question with a small first experiment and a stopping rule.
- Rank by expected value, cost, uncertainty reduced and relevance to current work. Show the reasons, not only a number.
- Use findings from one programme to raise or stop work in the other.
- Record negative and unclear results so they are not repeated.
- **It proposes; the human picks**, until there is a track record (recommended; the human confirms).
- Slice before starting.

**Order:** after phases 1, 8 and 9, and several recorded experiments.
