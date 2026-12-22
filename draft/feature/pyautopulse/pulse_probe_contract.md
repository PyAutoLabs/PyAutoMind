# Give every likelihood a stable evidence row

Type: feature
Target: pyautopulse
Repos:
- PyAutoPulse
- autolens_profiling
Autonomy: supervised
Consequence: judge
Unattended: never
Difficulty: medium
Epic: adaptation-pulse-insight
Phase: 2
Witness: old summaries and frozen snapshots validate unchanged; a new property record from a later release does not un-stamp a runtime baseline

Phase 2 of [Adaptation](../pyautobrain/adaptation_pulse_insight_epic.md). Read "Plan (2026-12-22)" there first. The human merges.

Extend `profiling-summary@3` with optional fields and no version bump. Absent stays valid.

- **Row identity:** one row per likelihood and instrument. `registry.yaml` lists producers, not likelihoods; the inventory is the producer catalogue. A setup id alone does not identify a likelihood.
- Add a `properties` measurement with a validated block. Each probe says passed, failed, inconclusive, unsupported or not measured. Expected or unexpected is recorded separately. No overall score.
- Start validating the existing `gradient` block, and add optional continuity fields to it.
- Add the property measurement to `DAY_ZERO_EXCLUDED` in `scripts/misc/tooling/catalogue_lifecycle.py`.
- Record failures such as out of memory: the `imaging/delaunay/ao` CPU gradient is noted only in a script today.
- Laptop records can never be `current`, and there is no cloud host class. Say how property records from small machines are kept without entering reference timings.
- PyAutoPulse merges first: an unknown measurement invalidates the whole capture.
- Test old summaries, duplicate identities and missing records. PyAutoFit is phase 16.

**Order:** can start now.
