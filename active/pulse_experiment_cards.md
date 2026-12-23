# Schedule runtime, property and gradient experiments

Type: feature
Target: pyautopulse
Repos:
- PyAutoPulse
Autonomy: supervised
Consequence: judge
Unattended: never
Difficulty: medium
Issue: https://github.com/PyAutoLabs/PyAutoPulse/issues/121
Issued: 2026-12-23
Epic: adaptation-pulse-insight
Phase: 9
Witness: one property and one gradient experiment run on the laptop and reach the Pulse page through receipts

Phase 9 of [Adaptation](../draft/feature/pyautobrain/adaptation_pulse_insight_epic.md). Read "Plan (2026-12-22)" there first. The human merges.

Pulse has never run an Adaptation step, and its one complete card needs RAL.

- Give runtime, properties and gradients their own campaign cards, with small variants, stopping rules and evidence routes.
- Three ready tasks have no card. The DelaunayNN numba timing task is also filed in PyAutoMind (`draft/feature/autolens_profiling/delaunay_nn_numba_optimal_remeasure_after_677.md`) with a different expected result. Human ruling, 2026-12-23, asked whether to keep the PyAutoMind copy and retire the PyAutoPulse one: "Yes". Retire `PyAutoPulse/tasks/numba_num_threads_pin_and_delaunay_nn_remeasure.md` with a link to the PyAutoMind copy.
- `gradient_cost_probe` was superseded on 2026-11-06; leave it.
- Preserve project-owned results and human rulings.

**Order:** after phases 4, 5 and 6.
