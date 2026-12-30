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

**The certified time above is out of date (2026-12-30).** PyAutoLens#997 and #998 made that solver faster. On one galaxy-scale source the solve alone fell from 17 to 2.5 ms on four cloud CPU cores. That is another model and not the whole likelihood, so it does not compare directly with the table. Time both solvers again before choosing: the decision rested on run time.

Evidence: PyAutoLabs/autolens_profiling#598, `wiki/research/adaptation_point_and_cluster_properties.md`.

Source: cloud Adaptation shift, 2026-12-27.
