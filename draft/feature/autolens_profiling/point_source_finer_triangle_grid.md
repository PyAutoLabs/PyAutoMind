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
- **One galaxy:** at 1e-5 the triangle solver gives the certified log likelihood to about 1e-4 (median) in all 900 models. The choice of 2026-12-27 still holds.
- **Two galaxies** (the second an isothermal sphere of 0.2 to 0.6 arcsec within 1.4 arcsec in y and x, no shear): the log likelihood is wrong by more than 1 in 32 of 800 random models with the starting grid of 0.2, 22 with 0.1 and 14 with 0.05. The certified solver is faster than both finer starting grids for 100 models.
- **How bright the lost images are:** faint. In 31 of those 32 models the image lost with the grid of 0.2 has a magnification of 0.10 to 0.48 (median 0.20), within 0.2 arcsec of the second galaxy. In the other, a direct solve lost nothing; that is not explained. A `magnification_threshold` near 0.5 might therefore remove most of these differences. That was not tried.
- Where they disagree, a triangle grid of 0.02 agrees with the certified solver in all but one model. There the extra certified image traces back to the source to 1e-15.
- Not covered: the A100, RAL CPUs, gradients. The random models do not fit the data, so 4 % is not the rate in a search.

Evidence: PyAutoLabs/autolens_profiling#598, `wiki/research/adaptation_point_and_cluster_properties.md`.

Source: cloud Adaptation shift, 2026-12-27.
