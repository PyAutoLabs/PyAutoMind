Shipped: the two same-redshift MGE sources in the `multi_galaxy_hard` N=40 cell no longer swap labels between runs. Closed by the human's /prm on 2026-12-17.

## Merged
- autolens_inference#80 (fa82416d, 2026-12-17): σ 0.1″ Gaussian priors on each source centre (`prior_policy: realistic_source_centres`), `relabel_sources()` in the row writer, and a one-off relabel of the two committed swapped rows (`nss_live500_del100_mcmc20/seed_1`, `nss_live500_del250_mcmc5/seed_1`); only their source entries moved. No runs were redone.

## At merge
- The PR's lint failed on `walltime validation is stale`: the exports were regenerated in the same commit as the results they stamp, so `producer_revision` could never match. Fixed by merging main and committing the regenerated exports separately (2826801); only `generated_at`, `producer_revision` and `source_commit` changed. Local gate: 580 passed, 1 skipped.

## Original prompt

# Source label switching in multi_galaxy_hard: two same-redshift MGE sources swap labels between…

Type: bug
Target: autolens_inference
Repos:
- PyAutoLens
- autolens_inference
- autolens_profiling
Difficulty: medium
Autonomy: safe
Priority: normal
Status: formalised
Consequence: judge
Review-minutes: 9
Unattended: ready
Lane: ral
Filed: 2026-12-09
Issued: 2026-12-09
Issue: https://github.com/PyAutoLabs/autolens_inference/issues/79

## Report (verbatim, human 2026-12-09)

> First: the two sources swap labels between runs
>
> Both sources are MGEs at the same redshift with identical priors, so the model has two identical modes
> with source_0 and source_1 exchanged. Each run found only one of them: I and the 500/250/5 run took one
> labelling; H, GalileanNS and the two 500/50/5 runs took the other. Without correcting for this, the
> sources look 100–270σ apart. Everything below is compared after swapping the labels back.

## Evidence (2026-12-09)

- Cell: `multi_galaxy_hard/mge/hst` (N=40; 3 lenses, shear, 2 MGE sources at z=1.0), model from
  `build_model_realistic` in `scripts/misc/searches/_multi_galaxy_hard.py` (autolens_inference, merged
  in autolens_inference#78). Truth: source_0 centre (0.05, 0.0), source_1 centre (-0.2, -0.45).
- Weighted `samples.csv` compared for six correct-mode runs: af.NSS I (500/100/20) and 500/250/5 put
  source_0 at (-0.20, -0.45); af.NSS H (250/125/40), both 500/50/5 seeds and GalileanNS (RAL job 419786)
  put source_0 at (0.05, 0.0). Unaligned, source parameters differ by 100–270σ between runs; after
  swapping labels, H and I agree to 0.10σ on every parameter.
- RAL paths: `/mnt/ral/jnightin/inference/autolens_inference_wt/multi-galaxy-hard-n40/output/autolens/samplers/multi_galaxy_hard/mge/hst/<leg>/jax_gpu_dense_fp64/seed_<n>/nss/<id>/files/samples.csv`;
  GalileanNS: `/mnt/ral/jnightin/development/galilean_ns/output/mgh40/galilean_ns_mgh40_a100_latent/354ebb2c526aa5294578e3241f4f3d32/files/samples.csv`.

## Consequences

- The `posterior` block of each exported row (and Insight's view of it) labels sources inconsistently
  across runs, so cross-run posterior comparisons are wrong unless labels are aligned.
- EP / graphical fits built on this cell could average factor moments across labellings and blur the
  two sources together.
- Each run's log Z covers one of two symmetric modes (an exact ln 2 offset, same for every run, so the
  sampler comparison is unaffected).
- Same risk for the pixelized follow-on (autolens_profiling#544) only if it keeps two parametric
  sources; any future cell with interchangeable same-plane components.

## Witness

*Witness:* `build_model_realistic` gives each source centre a prior that excludes the other source's truth (test in `test_multi_galaxy_hard.py`), and a unit test of the exporter/alignment guard maps a label-swapped posterior back so that source_0's centre is (0.05, 0.0).

## Likely fix (to decide in planning)

- Break the symmetry in the model: priors on each source centre centred on its observed position
  (as the lens centres already are, sigma 0.1"), or an ordering assertion on a source centre coordinate.
- And/or align labels in the exporter as a guard, and note the symmetry in the cell README.
- Existing rows: decide whether to relabel the stored posterior summaries or re-run.

<!-- formalised by the Intake (Conception) Agent on 2026-12-09 from file:/tmp/claude-1000/-home-jammy-Code-PyAutoLabs/8905f638-85ee-4e18-8170-0e42c1237a1d/scratchpad/intake_label.md -->
