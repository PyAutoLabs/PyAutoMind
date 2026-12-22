# Run Pulse and Insight independently

Type: feature
Target: pyautobrain
Repos:
- PyAutoBrain
Autonomy: supervised
Consequence: judge
Unattended: never

Phase 1 of [Adaptation](../pyautobrain/adaptation_pulse_insight_epic.md). Read the original request and shared design there.

In agents/conductors/batch/_brief.py and agents/physiology/process_adaptation.py, accept independent organ selection and caps within the existing Adaptation share. Qualify campaign IDs by owner. Keep legacy unambiguous briefs, reject collisions before dispatch and preserve explicit cross-board routes. In report, candidates, plan_record and the batch orchestrator track owner, shift, cost and evidence once per step. Share stop, review and resume rules. Replay Pulse only, Insight only, combined, ambiguous, parked, and old briefs in tests/test_physiology_adaptation.py and batch tests. Verify a blocked campaign cannot stall the other track or spend its budget.
