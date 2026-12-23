- issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/905
- completed: 2026-12-23
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/906, https://github.com/PyAutoLabs/PyAutoLens/pull/971
- summary: joint-fit figures for bands with different pixel sizes. `fit_stack.png` no longer has holes, and `fit_combined.png` has one source panel per band instead of the reference band's only.
- not in release 2026.12.23.1.

## Original prompt

# Joint figures: one source and one stack grid per band

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
- PyAutoLens
Themes:
- multi-band
- visualization
Difficulty: small
Autonomy: supervised
Priority: high
Status: formalised
Consequence: judge
Witness: a unit test stacks a band with larger pixels than the reference without holes; the 8a figures show one source per band
Review-minutes: 10
Unattended: ready
Lane: any
Epic: joint-inversion
Phase: 8a
Filed: 2026-12-22
Issued: 2026-12-22

Issues: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/905, https://github.com/PyAutoLabs/PyAutoLens/issues/970

In a joint fit of several bands, `fit_combined.png` and `fit_stack.png` show everything in terms of the reference dataset:

- **Stack:** every band is stacked on the reference dataset's pixels. A band with larger pixels (F160W at 0.13" against F814W at 0.05") lands on only some of them, so its row is full of holes.
- **Source:** only the reference band's source is drawn, labelled as the source of every dataset.
- **Legends:** rows are numbered, and nothing says which band a dataset belongs to.

## Plan
- Stack each band on the pixels of its own first dataset (the reference dataset for its band).
- Draw one source per band, on the band's first row.
- Name the band in the legends of `fit_combined.png`, `footprints.png` and `inversion_joint.png`.
- Figures of a single band do not change.

Found while rendering phase 8a of the joint-inversion epic (https://github.com/PyAutoLabs/autolens_visualization/issues/27).

Effective level: supervised; merge mode: human /prm.
