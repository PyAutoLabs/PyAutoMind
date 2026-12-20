# Phase 15b: a results PR merged at `/prm` counts as the human reading the results

Type: maintenance
Target: autolens_inference
Repos:
- autolens_inference
- autofit_inference
- autolens_profiling
Difficulty: small
Autonomy: safe
Priority: normal
Status: draft
Filed: 2026-12-20
Epic: autonomous-orchestrators
Phase: 15
Consequence: glance
Witness: each repo's AGENTS.md says a worker-written results PR merged by the human at `/prm` counts as the human reading and committing the results, and no other rule changed (the diff shows only that wording).
Review-minutes: 5
Unattended: never
Lane: any

## Why

The inference and profiling repos say results enter git only when a human who has read them
commits them. Adaptation (experiment orchestrator) has workers commit results on a branch and open
a PR. The human ruled on 2026-12-20 that their `/prm` merge of that PR counts as the human reading
the results (ruling 3 in `draft/research/pyautobrain/adaptation_orchestrator_plan_report.md`).

## What to build

- In `autolens_inference/AGENTS.md`, `autofit_inference/AGENTS.md` and
  `autolens_profiling/AGENTS.md`, add one or two sentences next to the existing "results enter git
  only when committed by a human" rule: a worker may commit results on a branch and open a PR; the
  human's merge at `/prm` is the human reading and committing them.
- Keep the wording the same in all three repos. Follow Brain `skills/WRITING_STYLE.md`.

## Out of scope

- Any other rule, exporter or results file.
- The `ACCEPTANCE_RULINGS` dict and pre-registered protocols stay as they are.

<!-- filed from the phase 15 plan (PyAutoBrain#866) -->
