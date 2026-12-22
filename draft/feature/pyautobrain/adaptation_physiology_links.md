# Link Adaptation from the Cockpit and PyAutoScientist

Type: feature
Target: pyautobrain
Repos:
- PyAutoBrain
- PyAutoScientist
- pyautolabs.github.io
Autonomy: supervised
Consequence: judge
Unattended: never
Difficulty: small
Epic: adaptation-pulse-insight
Phase: 14
Witness: Adaptation appears beside Homeostasis in both places, and both sets of tests pass

Phase 14 of [Adaptation](adaptation_pulse_insight_epic.md). Read "Plan (2026-12-22)" there first. The human merges.

- Add `adaptation_page` to `config/policy.yaml`.
- PyAutoScientist: `scripts/organism_board.py` hard-codes one Homeostasis entry; make it a loop.
- Cockpit: one entry in `PROCESSES` in `cockpit/index.html`, plus the counts in `tests/cockpit-state.cjs`. That repository has no PR checks, so run the tests by hand and ask before opening or merging.
- Give direct links to Pulse research, Insight research and the latest digests. Keep the overview short.
- Write down how future Growth, Metabolism and Physiology dashboards would share this code. Do not build them.

**Order:** after phase 13.
