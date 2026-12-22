# Publish the Adaptation dashboard

Type: feature
Target: pyautobrain
Repos:
- PyAutoBrain
Autonomy: supervised
Consequence: judge
Unattended: never
Difficulty: large
Epic: adaptation-pulse-insight
Phase: 13
Witness: from the page alone the human can say within ten seconds when it last ran, what it found, whether it is running, whether it helped and what it needs

Phase 13 of [Adaptation](adaptation_pulse_insight_epic.md). Read "Plan (2026-12-22)" there first. The human merges.

**One page with two equal programmes**, not two boards (human, 2026-12-22). The approved preview is `adaptation_dashboard_preview.html` in `Science/scratch/adaptation_epic_2026-12-22/` (laptop only).

Order: decisions; what it learned, whether it is running, whether it mattered; the two programmes; findings, with what was seen kept apart from what it means; productivity; findings into improvements; Pulse by research area; Insight; cost; recent shifts; the numbers.

- New files: `board/_adaptation.py` and `config/adaptation_metrics.yaml`. Import the Homeostasis theme, running card, charts and link helpers without editing them, with a test that every borrowed name still exists.
- `read_shift` skips shifts without maintenance, so read the phase 1 record instead.
- Say when one programme is getting little attention.
- No effectiveness score, and no target that rewards many small experiments. A clear no counts as much as a yes.
- Show 7, 30 and 90 day views only when there is enough history. Pulse and Insight coverage are different things; never merge them into one percentage.
- Pulse and Insight stay the authority on the research itself.
- Verify desktop, phone, empty and incomplete records.

**Order:** after phases 1 and 12, and Heart recovery phase 6. It can be built sooner as separate files if phase 6 is delayed.
