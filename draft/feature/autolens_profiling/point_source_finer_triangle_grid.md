# Point source: a finer triangle grid instead of the certified solver?

Type: feature
Target: autolens_profiling
Repos:
- autolens_profiling
- autolens_workspace
Themes:
- point-source
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: a table of largest step and time per call at precisions 0.001, 1e-4 and 1e-5 on the A100 and RAL CPU, and the human has chosen the value for the cell and the workspace examples.
Review-minutes: 10
Unattended: ready
Lane: any
Filed: 2026-12-27

Asked whether the point source should move to the certified solver, the human said it depends on run time (2026-12-27, in chat). Measured the same evening on one cloud CPU core:

| Solver | Largest step in log likelihood | One call |
|---|---:|---:|
| Triangle, precision 0.001 arcsec (now) | 0.16 | 2.3 ms |
| Triangle, 1e-5 | 0.002 | 2.8 to 3.4 ms |
| Certified | none | 17 to 18 ms |

A finer triangle grid removes the steps for about 25 % more time per batched call. The certified solver costs 7 to 8 times as much. **Decided by the human, 2026-12-27, in chat: use the finer triangle grid, once it has been checked on the A100 and RAL.** To check first:

- the same on the A100 and RAL CPU;
- a harder lens, where the triangle solver may miss an image. A finer grid does not fix that, and the certified solver does.

Evidence: PyAutoLabs/autolens_profiling#598, `wiki/research/adaptation_point_and_cluster_properties.md`.

Source: cloud Adaptation shift, 2026-12-27.
