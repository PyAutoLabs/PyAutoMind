# Adaptation step pulse-laptop-checks-mge_gradient_wrong_only_at_circle

Campaign `laptop-checks` (pulse), task `mge_gradient_wrong_only_at_circle`: one local step, its results committed on a branch by a cloud session and merged on the human's instruction in chat on 2026-12-25.

- results-pr: https://github.com/PyAutoLabs/autolens_profiling/pull/583 (merged 2026-12-25T11:04:05Z by Jammy2211, dbc5e0238a51)
- refresh: `pulse-refresh` dispatched to PyAutoLabs/PyAutoPulse
- next: the campaign is eligible again; its board's task status is the human's to move

## Original prompt

# Adaptation step pulse-laptop-checks-mge_gradient_wrong_only_at_circle

Type: experiment
Target: autolens_profiling
Consequence: judge
Issued: 2026-12-25

The human chose this experiment in chat on 2026-12-25 for one cloud session, not a shift.

```yaml
card:
  hypothesis: >-
    For Gaussian light (MGE), the gradient is wrong only at the perfect circle: on Hubble imaging,
    JWST imaging and SMA interferometry it fails at the first test point and passes at the
    ordinary point about 1% away.
  protocol: >-
    Run the version 3 gradient witness once per instrument and read the status it writes for each
    point (fd_sweep and ordinary_point; every direction must agree to 1 part in 10,000). Yes if all
    three fail at the first point and pass at the ordinary point. No if any of the three fails at
    the ordinary point. Unclear for anything else: a point not assessed, a first point that passes,
    or a run that stops. The likely causes are reported and never change the answer. No re-runs to
    change an answer. Euclid was already known (wrong, then right) and is not counted; Hubble was
    partly known from an earlier probe. Frozen at this card's commit.
  stop: The three witnesses are merged and judged, a run passes a limit, or the human parks it.
  compute: {packets: 0, partition: none, cpu-hours: 0, gpu-hours: 0}
  limits: {wall-minutes: 20, memory-gb: 12, threads: 8, compile-minutes: 3}
  runs:
    enough: 3
    why: >-
      One per instrument. The check has no random part: the points, directions and steps are fixed,
      so a repeat gives the same answer.
  dataset: imaging hst, imaging jwst and interferometer sma, all simulated
  depends-on:
    - https://github.com/PyAutoLabs/autolens_profiling/pull/581
    - https://github.com/PyAutoLabs/PyAutoPulse/issues/121
    - https://github.com/PyAutoLabs/autolens_profiling/blob/07a9cf2d00631a7c2bd4c95b25349f544fa357ba/wiki/research/gradient_correctness_sweep.md
  proposer: profiling-conductor
  routes: [pulse]
```

Results PR: https://github.com/PyAutoLabs/autolens_profiling/pull/583
Campaign status PR: https://github.com/PyAutoLabs/PyAutoPulse/pull/124

## Step result

Ran the version 3 gradient witness once each on Hubble imaging, JWST imaging and SMA interferometry, one at a time.

- At the perfect circle all three fail, in 3 of 3 directions.
- At the ordinary point all three pass, in 3 of 3 directions.
- The runs took 83, 149 and 77 s, with a peak of 6.8 GB. The limits of 20 minutes and 12 GB were enforced and not reached.
- The witness does not settle the cause at the circle.

What differed from the card: it ran on a 4-core cloud machine, not the 8-core laptop. The records are in `results/misc/gradient/mge_circle_cloud_2026_12_25/`, because the catalogue has no cloud machine type, so Pulse does not show them.

Left undone: no verdict is proposed. The card asks for that after the results are merged. The other two `laptop-checks` experiments were not run.
