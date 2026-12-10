## fixed-stage-problems-2a
- issue: https://github.com/PyAutoLabs/autolens_inference/issues/81 (closed)
- completed: 2026-12-10
- workspace-pr: https://github.com/PyAutoLabs/autolens_inference/pull/82 (merged 2026-12-10, merge commit de67083, head 8596cdb)
- tier: judge — merge mode: human /prm

## What shipped (phase 2a only)
- 8 fixed single-search comparison problems (fixed model + simulator dataset, no SLaM chaining): imaging/mge/hst, interferometer/mge/sma, group/mge/euclid, multi_galaxy/mge/hst, point_source_image/image_plane/simple, cluster/source_plane/simple, cluster/image_plane/simple, weak/isothermal/simple.
- One shared runner, `scripts/misc/searches/_fixed_problem.py` (rows at `results/<type>/<var>/<inst>/samplers/<model_variant>/<sampler>/explicit/<setup>/seed_n/search.json`, `pipeline: "search"`).
- Nautilus + af.NSS × seeds 0-2 on RAL A100 (campaign insight_phase2a, jobs 421427 / 421428): all 48 tasks exit 0 on 2026-12-10. 48 rows + 16 seed-0 `fit.png` committed.
- Exporter: `figures` field on records (`[{kind: "fit", path, sha256}]`); interferometer NSS chunk_size 20 (memory).
- Inference summary records 835 → 883; the 8 setups enter the Insight results table (Nautilus-only coverage 18 → 10).

## Results
- imaging, interferometer, group, point_source_image and weak: 3/3 for both samplers by the <3σ rule.
- NSS ln Z is noisier than Nautilus on the high-dimensional MGE problems, and +4–5 nats on cluster.
- Human acceptance ruling 2026-12-10 (c39e042): cluster/image_plane/simple, cluster/source_plane/simple and multi_galaxy/mge/hst fixed rows accepted on fit quality (completed and max log L ≥ log L at truth), declared in the exporter's `ACCEPTANCE_RULINGS`. The >3σ offsets are degenerate dPIE core/cut radii (cluster) or the dataset noise realisation (multi_galaxy lens_0 ell_comps_0), not the search. Caveat: the rule ignores evidence — NSS ln Z on multi_galaxy is up to ~30 nats below Nautilus.

## Traps / notes
- The first /prm stopped on red lint: `walltime_validation.json` carried a stale `producer_revision` (b2926d2); exports regenerated at c39e042 and pushed as 8596cdb.
- RAL worktree `/mnt/ral/jnightin/inference/autolens_inference_wt/fixed-stage-problems-2a` left in place (not removed by this close-out).

## Follow-up
- Phase 2b (the 10 pixelized setups and the adapt-image decision for them) re-filed as `draft/feature/autolens_inference/fixed_stage_comparison_problems_phase2b_pixelized.md`.

## Original prompt

# autolens_inference: fixed single-stage comparison problems per lens setup (Insight results table, phase 2)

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
Lane: any
Filed: 2026-12-09
Issued: 2026-12-09

## Why

Split out of `insight-results-table` at close-out (phase 1 shipped in
`complete/2026/12/insight-results-table.md`, PyAutoLabs/PyAutoInsight#45,
issue PyAutoLabs/PyAutoInsight#44). Phase 1's Insight results table only shows lens
setups where at least two samplers ran the same model + dataset hash (today
`multi_galaxy_hard/mge/hst` and `point_source/simple`). The other 18 lens setups are
Nautilus-only, so the board lists them in a coverage disclosure: "awaiting fixed-stage
problems (phase 2)".

## Scope

1. In autolens_inference, define one fixed single-stage comparison problem per lens
   setup (fixed model + dataset, no SLaM chaining) so samplers are compared on the
   same likelihood, with a Nautilus baseline per problem.
2. Export a fit PNG per run, with its path on the record, so Insight's detail page
   shows it through the commit-pinned raw URL.
3. Run the non-Nautilus samplers on these problems as RAL arrays (CPU arrays on
   `--partition=ral` only; read Mind `policy/hpc_ral.md` first), then ingest so the
   setups enter the Insight table.
4. Record truth offsets (or a producer acceptance ruling) so rows are eligible for
   "best".

## Approved plan — phase 2a (human, in chat 2026-12-09; effective level supervised, merge mode human /prm)

Task slug: `fixed-stage-problems-2a`, branch `feature/fixed-stage-problems-2a`.

- 8 setups: imaging/mge/hst, interferometer/mge/sma, group/mge/euclid,
  multi_galaxy/mge/hst, point_source_image/image_plane/simple,
  cluster/source_plane/simple, cluster/image_plane/simple, weak/isothermal/simple.
- New single-search leaves in `scripts/misc/searches/` modelled on `_multi_galaxy_hard.py`
  (rows at `results/<type>/<var>/<inst>/samplers/<model_variant>/<sampler>/explicit/<setup>/seed_n/search.json`,
  `pipeline: "search"`, no stage, dataset_id + model sha256, experiment_protocol). Fixed
  model + priors + simulator dataset, no SLaM chaining. Simple families reuse their
  modeling model; MGE families use the parametric model of their SLaM `mass_total[1]` stage.
  Shared code across families rather than 8 copies.
- Samplers: Nautilus (baseline) + af.NSS, seeds 0, 1, 2.
- Truth offsets via the `slam/_core.py` truth_delta_sigma helper; per-lens truth keys for multi_galaxy.
- Fit PNG (seed 0 only, skipped in smoke runs), ported from autolens_profiling's `_draw_fit`;
  committed beside the search.json; `figures: [{kind: "fit", path, sha256}]` on exported records
  as PyAutoInsight's inference-summary contract accepts.
- Verify exported rows against PyAutoInsight's validation offline.
- Laptop pilot on one cheap problem; RAL A100 arrays (campaign `insight_phase2a`, throttled %1).

## Deferred — phase 2b

The 10 pixelized setups (and the adapt-image decision for them) are deferred to phase 2b.
