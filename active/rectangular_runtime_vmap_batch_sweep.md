# Let the rectangular runtime cell time a list of batch sizes

Type: feature
Target: autolens_profiling
Repos:
- autolens_profiling
Themes:
- measurement-tools
Difficulty: small
Autonomy: supervised
Priority: medium
Status: formalised
Filed: 2026-12-27
Issued: 2026-12-27
Consequence: judge
Witness: on a CPU, the rectangular cell with a list of three small batches writes one JSON holding a median time per batch and the fitted fixed and extra times, and leaves the cell's runtime row unwritten; without the new flag the cell runs as before.
Review-minutes: 10
Unattended: never
Lane: any

Step 1 of the Pulse task `gpu_batch_gain_pilot`
(https://github.com/PyAutoLabs/PyAutoPulse/blob/main/tasks/gpu_batch_gain_pilot.md). That pilot fits A100
batch time as a fixed overhead plus a cost per extra likelihood. The point-source cell already takes
`--vmap-batches`. The rectangular runtime cell, `scripts/imaging/rectangular/likelihood_runtime.py`, times
one batch size, with ten repeats and the same model copied into every lane.

The sweep needs:

- a list of batch sizes, each compiled through vmap and timed as a median of at least 50 calls after warm-up;
- identical lanes for the judged batches, plus one batch of different draws that is reported and not judged;
- a result file of its own, so a sweep never touches the runtime row of record;
- no compute on RAL. The A100 job is a separate step and needs the human's go.

Human's words (chat, 2026-12-27): "yes, start on the autolens_profiling code change", then, after the Heart
RED reasons and the claim held by `pulse-experiment-cards` were shown: "yes, go ahead despite Heart RED and
share the repo". That covers planning and local code. Pushing needs a second yes, after the tests pass.
