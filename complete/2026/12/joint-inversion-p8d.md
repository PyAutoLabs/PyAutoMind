## joint-inversion-p8d
- issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/910
- issues: https://github.com/PyAutoLabs/PyAutoLens/issues/976
- completed: 2026-12-23
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/911
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/977
- workspace-pr: https://github.com/PyAutoLabs/autolens_workspace_developer/pull/155
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/911
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/977
- epic: joint-inversion (phase 8d)
- summary: `ResultImagingJoint.adapt_images_list_from(image_mesh, combine_bands=True)` adapts the shared mesh of the next joint fit to the source in every band. `FitImagingJoint.fit_on_dataset_from(index, dataset_index)` evaluates one dataset's galaxies on another's grid without resampling. PyAutoArray needed no change.
- witness: 8 noise seeds at the true lens, F814W and F160W, `AdaptSplit` optimized per fit (`autolens_workspace_developer/joint_inversion/README.md`). Red clump: the combined mesh gains 1203 to 2379 in F160W log evidence. 8b source: no change beyond the scatter of redrawing the mesh. A combined regularization image lowers the red clump's F160W evidence by 107 to 196.
- decision: human, 2026-12-23: the guidance recommends `combine_bands=True` with each band's own regularization image; the library default stays the reference band until a full pipeline fit has tested the combined mesh.
- not shipped here: the `slam/joint.py` guidance, re-filed as `draft/feature/autolens_workspace/joint_inversion_combined_mesh_guidance.md`.
- not run: independent review and workspace smoke tests. The witness PR was merged without CI (its repository has no workflows; approved by the human).
- trap: datasets do not build the sparse operator by themselves in a worker process. Call `apply_sparse_operator_cpu()`, or every fit is about 15 times slower.
- trap: for a small `signal_scale`, `AdaptSplit` depends mainly on `outer_coefficient * signal_scale`. Optimizing the parameters themselves stalls on that ridge, up to 29 below the best log evidence.

## Original prompt

# Joint inversion: a combined adapt image for the multi-wavelength mesh

Type: feature
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
- PyAutoLens
- autolens_workspace_developer
Themes:
- multi-band
- pixelization
Difficulty: medium
Autonomy: supervised
Priority: low
Status: formalised
Consequence: judge
Witness: on the 8b multi-wavelength source and on a second source with a red clump the reference band barely sees, joint fits on the reference-band mesh, the combined mesh, the combined mesh with a combined regularization image, and a control (the reference mesh redrawn from new noise) are compared over several noise seeds: log evidence difference, residuals of each band and source pixels on light seen in only one band; the human decides the default from that table.
Review-minutes: 20
Unattended: needs-slicing
Lane: any
Epic: joint-inversion
Phase: 8d
Filed: 2026-12-11
Issued: 2026-12-23

Issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/910

A follow-up of the `joint-inversion` epic
(`draft/feature/autoarray/joint_inversion_epic.md`), filed at the human's
request when signing off phase 0 (2026-12-11): "we should develop around a
reference band for now but have an issue somewhere for doing a combined
image". Not started until the multi-wavelength likelihood exists (after
phase 6) and its profiling dataset does (phase 8).

## Why

The joint inversion builds one source-plane mesh from the lens model and the
reference dataset only (rule R5, design note D7 at
https://github.com/PyAutoLabs/PyAutoArray/issues/733#issuecomment-7626706949).
In a multi-wavelength fit the mesh is therefore adapted to the reference
band's source. A source whose morphology changes with wavelength (a red bulge
against blue star-forming clumps) can be under-resolved in the other bands.

## Scope

- Build the image-plane mesh from a combined adapt image: the maximum over
  bands of each band's S/N-capped, max-normalised source model image,
  evaluated on the reference grid. It is a model evaluation, so nothing is
  resampled.
- Offer it as an option on the joint Analysis; the reference band stays the
  default until the witness says otherwise.
- Decide, with the same data, whether the regularization of each band should
  keep using its own band's adapt image (design note D9) when the mesh uses
  the combined one.
- Measure it (the witness) and write the result up as setup guidance.

## Out of scope

Rectangular meshes (their own item); per-band meshes (R5 forbids them);
changing the same-wavelength case, where every exposure sees the same source.

## Approved plan (human, chat 2026-12-23)

Where this section and the scope above differ, this section wins.

Pilot (true lens, F814W + F160W, 4 noise seeds, independent bands, `ConstantSplit`), change in log evidence against the reference-band mesh:

| Source | Mesh | F814W | F160W |
|---|---|---|---|
| like the 8b dataset | combined | -9 to +60 | 0 to +12 |
| red clump, faint in F814W | combined | -32 to +2 | +290 to +2134 |
| like the 8b dataset | control: reference mesh redrawn from new noise | -14 to +29 | -5 to +3 |

- The option is on the result (`ResultImagingJoint.adapt_images_list_from(image_mesh, combine_bands=False)`), not the Analysis: a Delaunay mesh's points are drawn between fits. The reference band stays the default.
- Each band's model image is scaled to its own peak S/N, not max-normalised: `HilbertSNR` needs absolute S/N and treats values below 2 as noise. The reference band contributes its S/N map, as today, so one band gives today's mesh.
- PyAutoArray needs no change.
- The witness gains the red-clump source: no pixel of the 8b dataset is seen only in F160W.
- The witness script goes in autolens_workspace_developer. `slam/joint.py` is updated as guidance only after autolens_workspace#769 merges and a release holds this work.
- PyAutoGalaxy and PyAutoLens are shared with `cluster-stacked-deflections` by the human's override; the files do not overlap.

Effective level: supervised; merge mode: human /prm.
