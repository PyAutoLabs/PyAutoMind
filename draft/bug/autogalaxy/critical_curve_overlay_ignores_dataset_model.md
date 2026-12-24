# Critical curves are drawn in the wrong place when a fit has a dataset_model

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
- PyAutoLens
Themes:
- visualization
Difficulty: medium
Autonomy: supervised
Priority: low
Status: formalised
Consequence: judge
Witness: with an offset or rotation, the plotted critical curves lie on the lensed arcs of the dataset's image; plots without a transform are unchanged.
Review-minutes: 8
Unattended: ready
Lane: any
Filed: 2026-12-24

Critical curves are computed in the reference frame, then drawn over images in the dataset's own frame. With a grid offset, rotation or linear map in the `dataset_model`, the overlay is displaced from the arcs by that transform. Seen 2026-12-24 while fixing interferometer fits (PyAutoLens#981). Imaging fits do the same.

This affects plots only, not likelihoods.

Source: cloud Growth run, 2026-12-24 (12 bugs); filed at the human's request.
