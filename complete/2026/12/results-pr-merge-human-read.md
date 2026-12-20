# Phase 15b: a results PR merged at /prm counts as the human reading results

Phase 15b of the autonomous-orchestrators epic. The human's ruling of 2026-12-20 is now in all three results repos, in one identical sentence:

> A worker may commit results on a branch and open a PR; the human's merge of that PR at `/prm` counts as the human reading and committing them. A job on RAL never commits results.

- PyAutoLabs/autolens_inference#87 (7dc6997f): amends the "Results are committed locally" bullet.
- PyAutoLabs/autofit_inference#21 (40f75cd1): adds the rule before the separate results/summary commit steps, which are unchanged.
- PyAutoLabs/autolens_profiling#560 (109ca895): adds the rule after the `hpc/sync` paragraph; the `LOCAL_PULL_ROOT` and `results/` steps are unchanged.
- PyAutoLabs/autolens_profiling#561 (a2a3101f): re-pins the likelihood_breakdown XLA line anchors to PyAutoArray main 1d14ed4f. They had gone stale after PyAutoArray dd06e7de (+48 lines in `inversion/abstract.py`) and 2e000492 (+9 lines in `operators/convolver.py`), which turned #560's lint red. The human asked for this fix in chat.

Witness held: each of the three rule diffs touches only `AGENTS.md` and shows only that wording. CI was green on all four PRs, and public-names and docs-scope were clean. The human gave the merge command in chat.

## Original prompt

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
Issued: 2026-12-20
Epic: autonomous-orchestrators
Phase: 15
Consequence: glance
Witness: each repo's AGENTS.md says a worker-written results PR merged by the human at `/prm` counts as the human reading and committing the results; in autolens_inference the existing rule is amended in place, and in autofit_inference and autolens_profiling the rule is inserted with their producer-specific steps unchanged (the diff shows only that wording).
Review-minutes: 5
Unattended: never
Lane: any

## Why

Only autolens_inference states the rule today: "Results are committed locally, from this
checkout, by a human reading them — never by a job on RAL" (`AGENTS.md`, ~line 187).
autofit_inference and autolens_profiling describe their own results workflows without it.
Adaptation (experiment orchestrator) has workers commit results on a branch and open
a PR. The human ruled on 2026-12-20 that their `/prm` merge of that PR counts as the human reading
the results (ruling 3 in `draft/research/pyautobrain/adaptation_orchestrator_plan_report.md`).

## What to build

The agreed rule: a worker may commit results on a branch and open a PR; the human's merge at
`/prm` is the human reading and committing them; a job on RAL never commits results.

- `autolens_inference/AGENTS.md`: amend the existing bullet ("Results are committed locally ...")
  to carry the agreed rule.
- `autofit_inference/AGENTS.md`: insert the agreed rule beside its results paragraph (~line 145).
  Keep its sequencing as is: commit the change under `results/` or to the exporter first, then
  regenerate `dashboard/summary.json` with `dashboard/records/` and commit them separately.
- `autolens_profiling/AGENTS.md`: insert the agreed rule beside its `hpc/sync` paragraph (~line 88).
  Keep its steps as is: pulls land under `LOCAL_PULL_ROOT`, and `results/` holds committed rows.
- Use the same sentence for the agreed rule in all three repos. Follow Brain
  `skills/WRITING_STYLE.md`.

## Out of scope

- Any other rule, exporter or results file, and each repo's producer-specific steps.
- The `ACCEPTANCE_RULINGS` dict and pre-registered protocols stay as they are.

<!-- filed from the phase 15 plan (PyAutoBrain#866) -->
