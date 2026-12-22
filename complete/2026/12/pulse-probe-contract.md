# Extend the Pulse format for likelihood properties, gradients and failures

Merged [PyAutoPulse #115](https://github.com/PyAutoLabs/PyAutoPulse/pull/115) at cec84dc9 on 2026-12-22, closing [#113](https://github.com/PyAutoLabs/PyAutoPulse/issues/113). Phase 2 of the adaptation-pulse-insight epic.

`profiling-summary@3` now accepts a `properties` measurement made of named checks, checks the shape of `gradient` blocks, and accepts measurements that failed. Existing files stay valid with no version change. Property records never enter timing totals or frozen baselines, and there is no overall score. Run with `--auto`; the independent review found 4 problems to fix, all resolved, and CI passed.

Left for phase 5: `DAY_ZERO_EXCLUDED` in autolens_profiling must gain `properties` before any property record is published. A property probe or metric may not have "score" in its name.

## Original prompt

# Give every likelihood a stable evidence row

Type: feature
Target: pyautopulse
Repos:
- PyAutoPulse
Autonomy: supervised
Consequence: judge
Unattended: never
Difficulty: medium
Epic: adaptation-pulse-insight
Phase: 2
Issued: 2026-12-22
Witness: old summaries and frozen snapshots validate unchanged

Phase 2 of [Adaptation](../draft/feature/pyautobrain/adaptation_pulse_insight_epic.md). Read "Plan (2026-12-22)" there first. The human merges.

Extend `profiling-summary@3` with optional fields and no version bump. Absent stays valid.

- **Row identity:** one row per likelihood and instrument. `registry.yaml` lists producers, not likelihoods; the inventory is the producer catalogue. A setup id alone does not identify a likelihood.
- Add a `properties` measurement with a validated block. Each probe says passed, failed, inconclusive, unsupported or not measured. Expected or unexpected is recorded separately. No overall score.
- Start validating the existing `gradient` block, and add optional continuity fields to it.
- `DAY_ZERO_EXCLUDED` in autolens_profiling moved to phase 5 (2026-12-22): that repository is claimed, and it matters only once property records exist.
- Record failures such as out of memory: the `imaging/delaunay/ao` CPU gradient is noted only in a script today.
- Laptop records can never be `current`, and there is no cloud host class. Say how property records from small machines are kept without entering reference timings.
- PyAutoPulse merges first: an unknown measurement invalidates the whole capture.
- Test old summaries, duplicate identities and missing records. PyAutoFit is phase 16.

**Order:** can start now.
