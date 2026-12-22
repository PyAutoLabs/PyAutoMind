# Run bounded inference experiments

Type: feature
Target: pyautoinsight
Repos:
- PyAutoInsight
Autonomy: supervised
Consequence: judge
Unattended: never
Difficulty: medium
Issue: https://github.com/PyAutoLabs/PyAutoInsight/issues/57
Issued: 2026-12-22
Epic: adaptation-pulse-insight
Phase: 8
Witness: one small experiment goes from a question to a human ruling, and its finding can be found from the Insight page

Phase 8 of [Adaptation](../draft/feature/pyautobrain/adaptation_pulse_insight_epic.md). Read "Plan (2026-12-22)" there first. The human merges.

- **First:** the pending verdict proposal for `gaussian-x3-release-drift` (autofit_inference#25). Nothing has been taken through to a ruling yet.
- Add a `knowledge/` folder to Insight, which has none, and say where it ends and PyAutoMemory begins.
- Write cards with small local variants. PyAutoFit test problems with known answers suit a laptop: their datasets are small and committed.
- Verify seeded recovery, a deferred large task and a review of existing results.
- Correct stale entries: `multi-galaxy-hard-samplers` still lists a closed blocker (autolens_inference#79).
- Keep sampler performance and calibration in Insight; link matching Pulse evidence.

**Order:** after phase 4. The verdict proposal can go first.
