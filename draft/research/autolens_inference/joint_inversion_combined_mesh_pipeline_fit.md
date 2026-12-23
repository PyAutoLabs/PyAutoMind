# Joint inversion: does the combined mesh hold up in a full pipeline fit?

Type: research
Target: autolens_inference
Repos:
- autolens_inference
Themes:
- multi-band
- pixelization
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: a table of full pipeline fits on the reference-band and combined meshes, over at least two noise seeds per source, giving the recovered lens parameters against the truth, the log evidence and the residuals of each band; the human decides the library default from it
Unattended: no
Lane: ral
Epic: joint-inversion
Phase: 8d
Filed: 2026-12-23

Phase 8d added a mesh adapted to the source in every band: `ResultImagingJoint.adapt_images_list_from(image_mesh, combine_bands=True)` (record: `complete/2026/12/joint-inversion-p8d.md`). The human decided on 2026-12-23 that the library default stays the reference band until a full pipeline fit has tested the combined mesh. This is that test.

What is known, at the true lens model with two bands and 500 mesh pixels (`autolens_workspace_developer/joint_inversion/README.md`):

- a red clump only F160W sees: the combined mesh gains 1203 to 2379 in F160W log evidence over 8 noise seeds;
- a source similar in both bands: no change beyond the scatter of redrawing the mesh, which reaches about 100.

What is not known, and this must answer:

1. Does the combined mesh bias, or improve, the lens parameters of a fit whose lens model is free?
2. Does residual lens light in either band attract mesh points and harm the fit? The mesh follows the brightest S/N of any band, so a poor lens subtraction in one band could spoil the mesh for all. Fit the lens light in the pipeline, and include a source of residuals such as lens light simulated with a profile the model does not have.
3. Do steps 1 and 2 hold for both sources of phase 8d?

Suggested route: the phase 8c chain, `multi_dataset/delaunay_joint_colour`, run with each mesh on the two sources of phase 8d. Each band's regularization keeps its own image. Compare against the scatter between noise seeds, not against zero.

Blocked until a tagged release contains PyAutoGalaxy#911, PyAutoLens#977 and PyAutoArray#778. Read `policy/hpc_ral.md`, estimate the cost first (the 8c runs of record, `draft/feature/autolens_inference/joint_inversion_p8c_runs_of_record.md`, give it), and get the human's go before anything is submitted.

If the default changes, that is a separate library prompt: it changes the mesh of every joint fit of several bands made with the new method.
