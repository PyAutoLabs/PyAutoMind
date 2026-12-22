# Bound mobile experiments on both tracks

Type: feature
Target: pyautobrain
Repos:
- PyAutoBrain
Autonomy: supervised
Consequence: judge
Unattended: never

Phase 2 of [Adaptation](../pyautobrain/adaptation_pulse_insight_epic.md). Read the original request and shared design there.

Check capabilities before selecting work and again at execution and resume. Mobile forbids RAL, SSH, GPU and remote packets. Default to one CPU worker, one thread, one task at a time under explicit total time, memory and evaluation caps including compilation. Require a declared small variant and enforceable limits. Otherwise review evidence offline or defer with reason and resume link. Test both tracks with missing JAX, unavailable datasets, oversized tasks and timeout. Trap any remote call. Keep local results out of reference timing comparisons.
