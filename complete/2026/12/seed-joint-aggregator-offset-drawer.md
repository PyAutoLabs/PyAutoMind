- completed: 2026-12-28
- workspace-pr: https://github.com/PyAutoLabs/autolens_workspace_test/pull/408
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/670

Cloud Growth shift of 2026-12-27. Merged on the human's command in chat ("Prm all").

- **What changed:** the `Drawer` has a fixed seed. **Witness held:** repeated runs give log evidences 3293.975657 and 1674.764303.

## Original prompt

# Seed the Drawer in joint/aggregator_offset.py

Type: test
Target: autolens_workspace_test
Repos:
- autolens_workspace_test
Themes:
- joint
Difficulty: small
Autonomy: safe
Priority: low
Status: formalised
Filed: 2026-12-27
Consequence: glance
Witness: `scripts/multi_dataset/joint/aggregator_offset.py` prints the same log evidences on two runs and passes.
Review-minutes: 2
Unattended: ready
Lane: any

`scripts/multi_dataset/joint/aggregator_offset.py` fits two points with `af.Drawer(..., total_draws=2)` and no seed, so its evidences differ on every run. The initializer rejects draws whose figures of merit agree to within `np.allclose`. The shift estimated that this fails about 3% of runs, which turns a sweep red for no real reason. That rate was not measured.

Pass `seed=1` to the `af.Drawer` call. A copy with that seed passed.

Source: follow-up of the cloud Growth shift of 2026-12-27 (PyAutoMind#669).

<!-- formalised by the Intake (Conception) Agent on 2026-12-27 from file:/tmp/claude-0/s/169261710173/scratchpad/file/seed_the_drawer_in_the_joint_aggregator_offset_script.md -->
