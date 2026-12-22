# Give every likelihood a stable evidence row

Type: feature
Target: pyautopulse
Repos:
- PyAutoPulse
Autonomy: supervised
Consequence: judge
Unattended: never

Phase 3 of [Adaptation](../pyautobrain/adaptation_pulse_insight_epic.md). Read the original request and shared design there.

Inventory Lens and Fit via registry.yaml and pulse/catalogue.py. Reuse setup IDs, version optional evidence by data, parameters, dtype, backend, hardware and revision. Keep lens-walltime as linked validation. Test old summaries, duplicate identities and missing records.
