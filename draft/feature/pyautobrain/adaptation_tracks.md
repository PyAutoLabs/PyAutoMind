# Run Pulse and Insight independently

Type: feature
Target: pyautobrain
Repos:
- PyAutoBrain
Autonomy: supervised
Consequence: judge
Unattended: never
Difficulty: medium
Epic: adaptation-pulse-insight
Phase: 10
Witness: Pulse only, Insight only and combined shifts all replay; a blocked programme never stops the other; old briefs still parse

Phase 10 of [Adaptation](adaptation_pulse_insight_epic.md). Read "Plan (2026-12-22)" there first. The human merges.

Already built: owner-qualified campaign ids, collision checks and one step row per campaign. Naming only one board's campaigns already gives a single-programme shift.

- Add `/adaptation`, `/adaptation pulse` and `/adaptation insight`, or their equivalent in the existing commands.
- Give each programme its own limits and cost inside one Adaptation share, with unused budget passing to the other (recommended; the human confirms).
- Check repository claims when a brief is composed, not only at the tick.
- Resume leaves a finished task marked ready; ask the human whether it may update the board.
- Allow Adaptation beside Homeostasis without Growth.
- Correct `agents/physiology/AGENTS.md`, which still says the tick does not call Adaptation.

**Order:** after PyAutoBrain#918 and Heart recovery phase 5, which change the same shift-planning code.
