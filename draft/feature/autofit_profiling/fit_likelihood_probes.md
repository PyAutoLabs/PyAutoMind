# Pair PyAutoFit likelihoods with the same checks

Type: feature
Target: autofit_profiling
Repos:
- autofit_profiling
- PyAutoPulse
Autonomy: supervised
Consequence: judge
Unattended: never
Difficulty: large
Epic: adaptation-pulse-insight
Phase: 16
Witness: PyAutoFit likelihoods appear in the same rows with runtime, properties and gradients, and existing search timings are kept

Phase 16 of [Adaptation](../pyautobrain/adaptation_pulse_insight_epic.md). Read "Plan (2026-12-22)" there first. The human merges.

PyAutoFit has no registered likelihoods today. Its 29 set-ups are search timings on about four toy problems, in `profiling-summary@2`, which has no place for gradients or properties. Two slices:

1. Move PyAutoFit to `@3`, with its own dataset types, and expose each likelihood as something that can be called directly.
2. Apply the phase 5 and 6 checks. Mark NumPy-only likelihoods as unsupported for gradients.

The exact-answer problems in autofit_inference (`correlated_nd` and the banana) are better controls than most current ones: ask the human whether to include them.

**Order:** independent of Heart recovery; after phases 2, 5 and 6.
