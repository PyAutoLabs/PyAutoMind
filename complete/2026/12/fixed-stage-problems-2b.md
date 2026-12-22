## fixed-stage-problems-2b
- issue: https://github.com/PyAutoLabs/autolens_inference/issues/83 (closed)
- completed: 2026-12-22
- workspace-pr: https://github.com/PyAutoLabs/autolens_inference/pull/89 (merged 2026-12-22, merge commit 46e0be1, head 0716b8a)
- tier: judge — merge mode: human /prm

## What shipped
- Fixed single-search comparison problems for the 10 pixelized setups: the 2a mass models with a fixed source pixelization and regularization, on a truth-derived adapt image.
- Nautilus + af.NSS × seeds 0-2 on RAL A100 (campaign insight_phase2b, jobs 421672 / 421673): all 60 tasks complete. 60 rows + 20 seed-0 `fit.png`. Summary records 896 → 956.
- Human ruling 2026-12-22 (`_RULING_2026_12_22`): group and multi_galaxy (delaunay, rectangular), imaging delaunay_nn and imaging rectangular accepted on fit quality, 35/36 runs. af.NSS imaging/rectangular seed 2 ended 95 below log L at truth and is not accepted.

## Results / caveats
- imaging/delaunay/hst and multi_dataset/delaunay/hst stay `not_assessed`: fits sit above the truth, but repeat runs of both samplers settle on different mass solutions (ln Z spreads 38 and 67, offsets up to 54 and 80 sigma).
- Both interferometer setups are within 3 sigma in every run, so no ruling was needed.
- The ruling is on fit quality, not evidence; af.NSS ln Z is noisier than Nautilus.

## Traps / notes
- Simulated datasets in a worktree older than the north-up default raise OrientationException in `test_fixed_problem.py`; delete and re-simulate, or test in a clean clone.
- Heart RED was overridden for development on 2026-12-10; the dev-ship gate was GREEN at PR-open.
- RAL worktree `/mnt/ral/jnightin/inference/autolens_inference_wt/fixed-stage-problems-2b` left in place.

## Original prompt

# autolens_inference: fixed single-stage comparison problems for the pixelized setups (Insight results table, phase 2b)

Type: feature
Target: autolens_inference
Repos:
- @autolens_inference
- @PyAutoInsight
Themes:
- inference
- samplers
Difficulty: large
Autonomy: supervised
Priority: medium
Status: draft
Consequence: judge
Unattended: never
Lane: ral
Filed: 2026-12-10
Issued: 2026-12-10

## Why

Split out of `fixed-stage-problems-2a` at close-out. Phase 2a shipped in
`complete/2026/12/fixed-stage-problems-2a.md`
(https://github.com/PyAutoLabs/autolens_inference/pull/82, issue
https://github.com/PyAutoLabs/autolens_inference/issues/81): 8 fixed single-search
comparison problems (the MGE, point-source, cluster and weak setups), Nautilus + af.NSS ×
seeds 0-2 on RAL A100. That cut the Insight table's Nautilus-only coverage from 18 setups
to 10. This prompt is what remains of the original phase 2 scope.

## Scope (deferred from phase 2, verbatim)

The 10 pixelized setups (and the adapt-image decision for them) are deferred to phase 2b.

The 10 setups (lens setups with results but no fixed single-search problem after 2a):

- imaging/delaunay/hst
- imaging/delaunay_nn/hst
- imaging/rectangular/hst
- interferometer/delaunay/sma
- interferometer/rectangular/sma
- group/delaunay/euclid
- group/rectangular/euclid
- multi_galaxy/delaunay/hst
- multi_galaxy/rectangular/hst
- multi_dataset/delaunay/hst

(`scripts/datacube/delaunay` has no results rows and is not in the Insight coverage list;
decide whether it belongs here.)

As in 2a: fixed model + priors + simulator dataset, no SLaM chaining; Nautilus baseline +
af.NSS, seeds 0-2; truth offsets or a producer acceptance ruling per row; seed-0 fit PNG
exported in the `figures` field; validate exported rows offline against PyAutoInsight; laptop
pilot on one cheap problem, then RAL A100 arrays (read Mind `policy/hpc_ral.md` first).
Decide first whether the fixed problem uses an adapt image (and which one), since there is no
preceding SLaM stage to supply it.

## Lessons from phase 2a that matter here

- Extend the shared runner `scripts/misc/searches/_fixed_problem.py`; do not add per-family copies.
- Pixelized memory: the 2a interferometer problem already needed NSS `chunk_size` 20; the
  multi-galaxy-hard-pixelized task ran Nautilus `n_batch` 20 and NSS `chunk_size` 20 for
  pixelized sources at N~35. Expect to need the same settings here.
- Gradients (only relevant if gradient samplers are added): rectangular (bilinear) gradients
  failed the finite-difference probe; delaunay and rectangular_rtu passed.
- Acceptance: the exporter's `ACCEPTANCE_RULINGS` now holds a human fit-quality rule
  (completed and max log L ≥ log L at truth) for rows whose >3σ offsets are degeneracies or the
  noise realisation. It ignores evidence (NSS ln Z on multi_galaxy/mge was up to ~30 nats below
  Nautilus), so any new ruling for a pixelized row needs the human's explicit OK.
- Revert local re-simulation noise under `results/misc/simulators` before committing.
