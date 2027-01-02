- completed: 2027-01-02

Built by cloud shift 2027-01-01-pm, no issue.

No pull request: the test was already seeded on 2026-12-28 by autolens_workspace_test `ff60440`.

## Original prompt

# Seed the Drawer in latent_integration_smoke.py

Type: test
Target: autolens_workspace_test
Repos:
- autolens_workspace_test
Themes:
- latent
Difficulty: small
Autonomy: safe
Priority: low
Status: formalised
Consequence: glance
Witness: `scripts/misc/latent/latent_integration_smoke.py` gives the same samples on two runs and passes.
Review-minutes: 2
Unattended: ready
Lane: any

`scripts/misc/latent/latent_integration_smoke.py` has the only other `af.Drawer` in the repository without a seed (`total_draws=4`). The initializer rejects draws whose figures of merit all agree, so a run can fail by chance. With four draws this is much less likely than it was in `joint/aggregator_offset.py`, which autolens_workspace_test#408 fixed.

Pass `seed=1` to the `af.Drawer` call.

Source: cloud Growth shift of 2026-12-27 (PyAutoMind#670).

<!-- formalised by the Intake (Conception) Agent on 2026-12-28 from file:/tmp/claude-0/s/430080212897/scratchpad/file2/latent_smoke_seed.md -->

**Already done on 2026-12-28:** autolens_workspace_test commit ff60440 added `seed=1`. Checked on 2027-01-01: two runs pass with identical samples, and no other Drawer in the repository is without a seed. This draft can be retired.
