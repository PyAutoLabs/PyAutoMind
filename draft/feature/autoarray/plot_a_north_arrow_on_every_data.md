# Plot a north arrow on every data image (imaging, interferometer, point source)

Type: feature
Target: PyAutoArray
Repos:
- PyAutoArray
- PyAutoGalaxy
- PyAutoLens
Difficulty: large
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: glance
Witness: a plot of a north-up imaging dataset's data (`sky_frame == "north_up"`) draws a north arrow with an east arrow, and so does the data panel (top left) of the imaging fit subplot (`fit.png`); the same holds for an interferometer dataset's dirty image and its fit subplot, and for a point-source dataset's data plot; a dataset whose sky frame is unknown (`native`) draws no arrow, so no plot ever shows a direction it cannot vouch for; unit tests check the arrow artist is present or absent on each of these figures
Review-minutes: 2
Unattended: needs-slicing
Lane: any

## Original request (verbatim)

> Can we also intake an issue to plot north arrow on all data images (so it therefore also appears on a plot like the fit.png subplot which has data top left). Same for interferometer and point sources.

## Context

Since the north-up default switch (released 2026.12.14.1), a dataset loaded from a standard FITS file, or with `orientation="north_up"` or `"wcs"`, is in the north-up frame: +y north, +x west, so east is left. Datasets, masks and interferometer datasets carry a `sky_frame` property that records this (`autoarray/dataset/abstract/dataset.py`, `mask_2d.py`, `dataset/interferometer/dataset.py`). No plot shows the orientation today, so a reader of `fit.png` cannot tell which way is north.

## Scope

- Draw a small north (and east) arrow on every plot of the data itself, so it appears wherever that panel is reused: the data panel at the top left of the imaging fit subplot, the dirty image of interferometer data, and point-source data plots.
- Draw it only when the frame is known to be north-up. A `native` (unknown) frame draws nothing.
- Put the arrow in the shared plotting layer (PyAutoArray `plot/visuals` or `mat_plot`) so PyAutoGalaxy and PyAutoLens plotters pick it up, rather than adding it plotter by plotter.

## To decide in the plan

- Where the dataset's `sky_frame` reaches the plotter (point-source datasets may not carry one yet).
- Whether model images, residuals and source reconstructions also get the arrow, or only the data. The request is data images; source-plane panels should not get one.
- Arrow style and placement (corner, size, label) and a config switch to turn it off.
- Whether the visualization repos (`autolens_visualization`, `autogalaxy_visualization`) need a re-render; they are re-rendered each release anyway.

<!-- formalised by the Intake (Conception) Agent on 2026-12-18 from file:/tmp/claude-1000/-home-jammy-Code-PyAutoLabs/a3efdf12-7e9e-401d-b416-42ed566d8d79/scratchpad/north_arrow.md -->

## Answers from the human
- Q66 (2026-12-18, ruling claimed, shift 2026-12-18-am): (b) keep for an attended session: plot_a_north_arrow_on_every_data is the epic ledger; its phases come in through the epic (sliced 2026-12-18 into 3 children; phase 1 is PyAutoArray#752).
- Q67 (2026-12-18, ruling unattended, shift 2026-12-18-am): (b) keep for an attended session: plot_a_north_arrow_on_every_data is the epic ledger; its phases come in through the epic (sliced 2026-12-18 into 3 children; phase 1 is PyAutoArray#752).
