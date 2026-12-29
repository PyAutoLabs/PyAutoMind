# On CPU, send the models of a Nautilus batch to JAX in small groups

Type: feature
Target: autofit
Repos:
- PyAutoFit
- autolens_profiling
Themes:
- jax
- samplers
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: on 1, 4 and 8 cores, paired replays of recorded Nautilus batches give the time per model at group sizes 1, 2, 5, 10, 25 and 50 for imaging Gaussian light and one pixelized cell; if a small group is at least 10% faster on every core count, a seeded search with it gives the same samples and evidence as today.
Review-minutes: 8
Unattended: ready
Lane: any
Filed: 2026-12-29

On one CPU core a Gaussian-light model costs almost twice as much in a batch of 50 as alone. Ten recorded batches of a real Nautilus search (HST, 15 free parameters), the same 50 models in groups:

| Models per group | 1 | 2 | 5 | 10 | 25 | 50 |
|---|---:|---:|---:|---:|---:|---:|
| ms per model, median | 32 | 38 | 41 | 66 | 53 | 59 |

One at a time took 48% (95% interval 43 to 54%) off the same models, with the same log likelihoods. If that holds in a search, it takes about 39% off the sampling time. Nautilus would keep its batch of 50, so the samples would not change.

**Test several cores first.** Users give JAX every core, and a large batch may be shared out better there. Then small groups could be slower. The likely cause is that 50 models do not fit in the processor's cache; this was not tested. The 10 in the table looks like noise from the shared machine. It says nothing about GPUs, where large batches are the point.

A smaller lead from the same search: Nautilus writes its whole checkpoint again at every new bound. That was 6% of the sampling, and 10% late in the search.

Source: cloud Adaptation shift, 2026-12-29 (PyAutoLabs/autolens_profiling#603). Note: `wiki/research/adaptation_mge_nautilus.md`.
