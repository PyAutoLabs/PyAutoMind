# Phase 7a S8: Tier C: mixed-precision and GPU goldens against an fp64 oracle (RAL)

Type: research
Target: autolens_profiling
Repos:
- autolens_profiling
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-11-29
Epic: autonomous-orchestrators
Phase: 14
Consequence: judge
Witness: the RAL array report lists every case × {gpu fp64, mixed} with measured scatter; tolerance table 2b is updated by a `judge` PR
Review-minutes: 20
Lane: ral
Unattended: never
Depends-on: S1

Slice S8 of phase 7a (golden-number invariance and numpy/JAX/numba parity gates). It runs inside phase 14, the maintenance orchestrator. The plan is `Science/scratch/phase_7a_plan_2026-11-29/plan.md` (approved 2026-11-29, PyAutoBrain#765); read its sections 2a–2f before starting.

## What

Run the golden cases on GPU fp64 and mixed precision as a RAL array, never on the laptop. Measure the scatter and settle the plan's † rows (fp64 vs mixed is not yet measured at likelihood level).
