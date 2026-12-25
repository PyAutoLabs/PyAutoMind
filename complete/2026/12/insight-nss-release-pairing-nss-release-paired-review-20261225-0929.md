# Adaptation step insight-nss-release-pairing-nss_release_paired_review

Campaign `nss-release-pairing` (insight), task `nss_release_paired_review`: one local step, its results committed on a branch by a cloud session and merged on the human's instruction in chat on 2026-12-25.

- results-pr: https://github.com/PyAutoLabs/autofit_inference/pull/26 (merged 2026-12-25T10:59:15Z by Jammy2211, 028a9be12945)
- refresh: `insight-refresh` dispatched to PyAutoLabs/PyAutoInsight
- next: the campaign is eligible again; its board's task status is the human's to move

## Original prompt

# Adaptation step insight-nss-release-pairing-nss_release_paired_review

Type: experiment
Target: autofit_inference
Consequence: judge
Issued: 2026-12-25

The human chose this experiment in chat on 2026-12-25 for one cloud session, not a shift.

```yaml
card:
  kind: review
  hypothesis: >-
    At PyAutoFit 2026.12.20.1, af.NSS gives the same ln Z as wave 2 did, seed by seed, on
    gaussian_x3_blend data seed 1.
  protocol: >-
    Pair the 21 release-check rows (search seeds 0-20) with the wave-2 rows of the same
    seeds, and take the difference in log_evidence. Yes, unchanged, if at least 19 of the 21
    pairs agree within 0.01 nat. Otherwise unclear: the two sets ran on different machines
    (laptop and RAL), so a mismatch may be rounding that grew, not a change in the search. This review
    can never read no. Seed 0 was already known to agree when this card was written; the
    other 20 pairs had not been compared. Also known: wave 2 accepted 12 of these 21 seeds,
    the same total as the release check. Frozen at this card's commit.
  stop: The 21 differences are tabled, merged and judged, or the human parks it.
  compute: {packets: 0, partition: none, cpu-hours: 0, gpu-hours: 0}
  limits: {wall-minutes: 5, memory-gb: 2, threads: 1}
  dataset: gaussian_x3_blend data seed 1, committed rows only
  depends-on:
    - https://github.com/PyAutoLabs/autofit_inference/tree/d42a780cf3a0274ccd57eabb143bdf383d5495c9/results/release_checks/pyautofit_2026.12.20.1
    - https://github.com/PyAutoLabs/autofit_inference/tree/d42a780cf3a0274ccd57eabb143bdf383d5495c9/results/searches/gaussian_x3_blend/data_seed1/nss/n_live_200_mcmc_steps_50/ral_jax_cpu_fp64_cache_warm
    - https://github.com/PyAutoLabs/autofit_inference/pull/25
  proposer: protocol
  routes: [insight]
```

Results PR: https://github.com/PyAutoLabs/autofit_inference/pull/26
Campaign status PR: https://github.com/PyAutoLabs/PyAutoInsight/pull/61

## Step result

Read the 21 pairs of committed rows (search seeds 0-20) at autofit_inference `d42a780c`. No search was run.

- 21 of 21 pairs agree within 0.01 nat. The largest difference in ln Z is 2.9e-12 nat.
- Every pair used the same number of likelihood evaluations.
- The machine (RAL, laptop) and JAX (0.10.2, 0.12.0.1) differed as well as PyAutoFit (`df6d218f`, `6bbd287f`).
- Wave-2 ln Z scatters by 1.23 nat between these seeds.

This covers one search, one setting and one dataset, and says nothing about speed.

Left undone: no verdict is proposed. The card asks for that after the results are merged.
