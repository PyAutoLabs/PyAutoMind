# Publish independent shift digests

Type: feature
Target: pyautobrain
Repos:
- PyAutoBrain
Autonomy: supervised
Consequence: judge
Unattended: never

Phase 10 of [Adaptation](../pyautobrain/adaptation_pulse_insight_epic.md). Read the original request and shared design there.

In agents/conductors/batch/_digest.py render one anchored digest per participating track, standalone or Auto. Include accomplishments, resources, decisions, evidence and next experiment. Archive by shift and owner. Test partial runs and shared outcomes with a single review action.
