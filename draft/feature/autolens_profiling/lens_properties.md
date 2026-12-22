# Measure likelihood properties

Type: feature
Target: autolens_profiling
Repos:
- autolens_profiling
Autonomy: supervised
Consequence: judge
Unattended: never

Phase 4 of [Adaptation](../pyautobrain/adaptation_pulse_insight_epic.md). Read the original request and shared design there.

Pair runtime callables with deterministic repeats, finite counts, seeded interior and boundary sweeps and one-sided slopes over shrinking steps. Separate domain rejection from unexpected NaNs and infinities. Use known-noise mocks and analytic controls where available. Report bias and scatter with uncertainty over replicates. Export linked evidence and test smooth, kinked and broken fixtures.
