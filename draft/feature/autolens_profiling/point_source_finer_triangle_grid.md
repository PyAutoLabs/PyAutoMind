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
- ~~a harder lens, where the triangle solver may miss an image~~ checked 2026-12-27, below.

**Harder lenses (one cloud CPU core, positions only).** 1500 random models per row; the reference is the certified solver. Images fainter than magnification 0.1 are left out by both. Lens: isothermal ellipse with shear. "Two galaxies" adds an isothermal sphere of 0.2 to 0.6 arcsec at a random place within 2 arcsec.

| Triangle solver | One galaxy: models with a lost image | Two galaxies |
|---|---:|---:|
| Precision 0.001, starting grid 0.2 arcsec (now) | 3 of 1500 | 183 of 1499 |
| Precision 1e-5, starting grid 0.2 | 3 of 1500 | 183 of 1499 |
| Precision 1e-5, starting grid 0.1 | not run | 82 of 1499 |
| Precision 1e-5, starting grid 0.05 | not run | 26 of 1043 |

- The finer precision removes the steps but recovers no lost image. A finer starting grid recovers some, at 2 and 7 times the cost per solve (6.2, 13.7 and 44.9 ms).
- With the starting grid of 0.2, 159 of the 185 lost images are within 0.3 arcsec of the small galaxy.
- So the finer precision suits a lens with one galaxy. With several, the certified solver is the safe one. It refuses a `PowerLaw` mass, though.
- How bright the lost images are was not looked at.

**Timed again after PyAutoLens#997 and #998 (2026-12-30, asked for by the human in chat).** The certified solver now costs about 2 to 3 times the finer triangle grid, not 5 to 8 times. Whole likelihood of `likelihood_runtime_solved.py`, one cloud CPU core, both solvers on the same models in turn, ms per model:

| Solver | One galaxy, 1 model | 3 in a batch | 100 in a batch | Two galaxies, 1 model | 100 in a batch |
|---|---:|---:|---:|---:|---:|
| Triangle, 0.001 (now) | 1.5 | 1.8 | 2.0 | 2.3 | 2.4 |
| Triangle, 1e-5 | 1.9 | 2.2 | 2.3 | 2.9 | 2.7 |
| Triangle, 1e-5, starting grid 0.1 | not run | not run | not run | 6.4 | 8.8 |
| Triangle, 1e-5, starting grid 0.05 | not run | not run | not run | 23.4 | 32.4 |
| Certified | 3.4 | 6.2 | 5.7 | 4.9 | 7.5 |
| Certified, before both PRs | 13.6 | 16.9 | 19.2 | not run | not run |

- The last row ran beside other jobs, which made the triangle solver 10 to 30 % slower, so its gain is a little overstated. The table of 2026-12-27 is of another likelihood cell, so its times differ.
- **One galaxy:** at 1e-5 the triangle solver gives the certified log likelihood to about 1e-4 (median) in all 900 models, which are close to the truth. Over wider priors it is wrong by more than 1 in 3 of 2800 (below). The choice of 2026-12-27 still holds.
- **Two galaxies** (the second an isothermal sphere of 0.2 to 0.6 arcsec within 1.4 arcsec in y and x, no shear): the log likelihood is wrong by more than 1 in 32 of 800 random models with the starting grid of 0.2, 22 with 0.1 and 14 with 0.05. The certified solver is faster than both finer starting grids for 100 models.
- **How bright the lost images are:** faint. In 31 of those 32 models the image lost with the grid of 0.2 has a magnification of 0.10 to 0.48 (median 0.20), within 0.2 arcsec of the second galaxy. In the other, JAX dropped a bright image at its limit of 20 triangles (below).
- Where they disagree, a triangle grid of 0.02 agrees with the certified solver in all but one model. There the extra certified image traces back to the source to 1e-15.
- Not covered: the A100, RAL CPUs, gradients. The random models do not fit the data, so 4 % is not the rate in a search.

**A magnification threshold of 0.5 instead of 0.1 (2026-12-30, asked for by the human in chat).** It removes most of the triangle solver's errors with two galaxies and costs no time. Models with a log likelihood wrong by more than 1, precision 1e-5, against the certified solver at the same threshold:

| Threshold | Two galaxies, starting grid 0.2 | Starting grid 0.1 | Starting grid 0.05 | One galaxy, starting grid 0.2 |
|---|---:|---:|---:|---:|
| 0.1 (now) | 190 of 4800 | not run | not run | 3 of 2800 |
| 0.3 | 67 of 4800 | not run | not run | 3 of 2800 |
| 0.5 | 10 of 4800 | 1 of 4000 | 0 of 4000 | 3 of 2800 |

- 800 of the models are those above; the others are new. All are drawn from the central 96 % of the priors, so most do not fit the data.
- **Models that fit.** Eight two-galaxy lenses for which the triangle solver had lost an image, with new data (images brighter than 0.5, 0.05 arcsec scatter) and models within 15 of the best log likelihood. Wrong by more than 0.1: 1157 of 2205 models at 0.1, and 63 at 0.5, of which 61 belong to one lens. No error is above 0.9, because one extra faint image changes this likelihood by at most 0.9 there.
- **Time** per model, 100 in a batch, two galaxies: 2.8 ms at both thresholds; certified 7.2 ms at both.

**Applied 2026-12-31 (the human, in chat: "yes apply those settings to the profiling script and workspace examples").** Precision 1e-5 and threshold 0.5, merged the same day as PyAutoLabs/autolens_profiling#604 and PyAutoLabs/autolens_workspace#779: the image-plane cell (runtime, solved runtime, breakdown) and the 13 examples which fit a point source. Simulators keep 0.001 and 0.1.

- The pinned log likelihoods move from 7.1966 to 7.2227 (plain) and from 7.7432 to 7.7334 (solved). The certified solver gives 7.2228 and 7.7335.
- Time of the solved likelihood, one cloud CPU core, after PyAutoLens#1002: 1.65 to 2.30 ms for one model, 2.4 to 2.9 ms per model for 3 in a batch.
- The faintest observed image has a magnification of 2.8 in the simulated examples and about 1.2 in RXJ1131 (isothermal ellipse with shear, fitted to the positions).
- Still to do: the A100 and RAL CPU.

**Found unsafe 2027-01-01.** With 0.5 the solver deletes an observed image fainter than that, and the fit then rejects the true lens. For an isothermal lens this is every double with a flux ratio above 5:1. The 0.2 starting grid also misses such images at any threshold (62 of 165). The threshold went back to 0.1 the same day (autolens_workspace#781, autolens_profiling#608). The grid is ruling R1 of the `image-count` epic (`draft/feature/autolens/image_count_epic.md`); take the A100 and RAL timings with the settings it fixes.

What 0.5 does not repair:

- **JAX drops images without a warning.** In 3 of the 10 failures NumPy finds every image, but JAX keeps 20 triangles per step (`MAX_CONTAINING_SIZE` in PyAutoArray, `structures/triangles/array.py`) and cuts off the rest, here a whole image. With 60, all three are right and the 4000 new models have 7 errors instead of 9. That took 5.0 ms per model, against 2.8 ms. **Fixed 2026-12-31 by PyAutoLens#1002** (`complete/2026/12/jax-point-solver-keeps-more-triangles.md`): the first four steps keep more, for 12 to 15 % more time. The times of the triangle solver in this file are from before that fix.
- **One galaxy:** the 3 failures each lose one very bright image (magnification 140 to 310) beside a critical curve. A starting grid of 0.05 finds them.
- The other 7 lose an image of magnification 0.50 to 0.82 near the second galaxy.

Evidence: PyAutoLabs/autolens_profiling#598, `wiki/research/adaptation_point_and_cluster_properties.md`.

Source: cloud Adaptation shift, 2026-12-27.
