# Pair Fit likelihoods with the same probes

Type: feature
Target: autofit_profiling
Repos:
- autofit_profiling
Autonomy: supervised
Consequence: judge
Unattended: never

Phase 6 of [Adaptation](../pyautobrain/adaptation_pulse_insight_epic.md). Read the original request and shared design there.

Apply both contracts to registered likelihoods using existing experiment entry points and analytic toy controls. Mark unsupported JAX and non-likelihood cases explicitly. Check coverage, bounded CPU execution and catalogue compatibility.
