# Adaptation step insight-gaussian-x3-release-drift-nss_blend_release_check

Campaign `gaussian-x3-release-drift` (insight), task `nss_blend_release_check`: one local step, its results committed on a branch by a shift worker and merged by the human at /prm (that merge is the human reading them).

- results-pr: https://github.com/PyAutoLabs/autofit_inference/pull/25 (merged 2026-12-21T12:47:52Z by Jammy2211, d42a780cf3a0)
- refresh: `insight-refresh` dispatched to PyAutoLabs/PyAutoInsight
- next: the campaign is eligible again; its board's task status is the human's to move

## Original prompt

# Adaptation step insight-gaussian-x3-release-drift-nss_blend_release_check

Type: experiment
Target: autofit_inference
Consequence: judge
Campaign: gaussian-x3-release-drift (organ insight, task nss_blend_release_check)
Results PR: https://github.com/PyAutoLabs/autofit_inference/pull/25

## Card

```yaml
card:
  hypothesis: >-
    At PyAutoFit 2026.12.20.1, af.NSS (n_live 200, 50 MCMC steps) on gaussian_x3_blend
    data_seed1, jax_cpu fp64, is accepted under gaussian_x3@2 at a rate consistent with
    wave 2 (158/250 at pin df6d218f10cd; Wilson 95% [0.571, 0.689]).
  protocol: >-
    Search seeds 0-29, one run each, on the laptop CPU (config local_jax_cpu_fp64,
    warm compile cache), run with --wave 2 --release-check (autofit_inference#23), with
    rows written under results/release_checks/pyautofit_2026.12.20.1/ through
    --results-root, outside results/searches/, so the wave-2 judge, catalogue and
    exporter never see them. Each row carries the runner's gaussian_x3@2 verdict
    (_protocol.verdict against the committed jax_cpu data_seed1 reference); a run that
    errors or is killed counts as rejected. With k accepted of
    the n judged (n >= 20, else inconclusive), the Wilson 95% interval of k/n decides:
    regression if its upper bound is below 0.571 (n=30: k <= 11), improvement if its
    lower bound is above 0.689 (n=30: k >= 26), otherwise consistent (n=30: 12-25).
    The thresholds and cut-offs are frozen at this card's commit, before any row exists.
  stop: >-
    The 30 rows (or at least 20, if the 30-minute cap cut the pilot short) are merged
    and judged, or the human parks it.
  compute: {packets: 0, partition: ral, cpu-hours: 0, gpu-hours: 0}
  proposer: protocol
  routes: [insight]
```


## Step result

Local pilot under the 30-minute cap: seeds 0-20 wrote rows, seed 21 killed by the cap (counted rejected), seeds 22-29 not started. 12 of 22 judged runs accepted under gaussian_x3@2 at PyAutoFit 6bbd287fd (2026.12.20.1). After the merge at /prm, the card's frozen protocol proposes the verdict (adaptation propose); the human rules on it.
