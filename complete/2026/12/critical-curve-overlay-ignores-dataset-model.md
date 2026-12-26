- completed: 2026-12-26
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/928
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/989
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/667

Fixed across PyAutoGalaxy#928 and PyAutoLens#989, both merged on 2026-12-26 on the human's word in chat. Their pending releases are tracked in `galaxy-model-visibilities-drop-ordinary-light.md`.

- **What changed:** critical curves are mapped into the dataset's frame before they are drawn. Joint fits left the curves out for such datasets, and now draw them. Plots only.
- **Witness met:** figures checked by eye for an offset with a rotation, and a linear map with a flip. Plots without a transform are pixel-identical.
- **Not tested directly:** the curves on joint-fit figures, which were checked by reading.
- **Left, not filed:** with a `dataset_model`, the "Model Image" and galaxy panels have axes shifted by the offset.

## Original prompt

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
