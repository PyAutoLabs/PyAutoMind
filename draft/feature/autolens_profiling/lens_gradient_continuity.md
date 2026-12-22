# Measure gradient continuity and cost

Type: feature
Target: autolens_profiling
Repos:
- autolens_profiling
Autonomy: supervised
Consequence: judge
Unattended: never

Phase 5 of [Adaptation](../pyautobrain/adaptation_pulse_insight_epic.md). Read the original request and shared design there.

Extend scripts/misc/gradient/harness.py and tooling/gradient_witness.py. Preserve synchronized first and warm timings and fp64 directional checks. Measure how nearby gradients converge as spacing shrinks. Report absolute and relative error, cost ratio and uncertainty near precision limits. Test quadratic, near-zero, kink and incorrect derivatives.
