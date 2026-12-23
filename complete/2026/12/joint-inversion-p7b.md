- issue: https://github.com/PyAutoLabs/PyAutoArray/issues/779
- issues: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/908, https://github.com/PyAutoLabs/PyAutoLens/issues/974
- completed: 2026-12-23
- library-pr: https://github.com/PyAutoLabs/PyAutoArray/pull/780, https://github.com/PyAutoLabs/PyAutoGalaxy/pull/909, https://github.com/PyAutoLabs/PyAutoLens/pull/975
- summary: Joint-inversion phase 7b. The reference dataset builds a rectangular mesh once (`aa.RectangularSharedMesh`) and every dataset maps onto it, in joint fits and in `shared_preloads`. All five rectangular meshes are supported.
- release-note: `shared_preloads` fits with a rectangular mesh change, because each exposure used to rebuild its own mesh (numbers in PyAutoLens#975).
- checked: one dataset equals an ordinary fit; no mesh edge differs between offset and rolled exposures; sparse equals mapping; JAX equals NumPy except the follow-up; colour regularization.
- follow-up: draft/bug/autoarray/rectangular_bilinear_adapt_image_jax_numpy_mismatch.md

## Original prompt

# Joint inversion: rectangular meshes built from a mesh-defining grid

Type: feature
Target: PyAutoArray
Repos:
- PyAutoArray
- PyAutoGalaxy
- PyAutoLens
Themes:
- multi-band
- pixelization
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: for `RectangularUniform` and the adaptive rectangular meshes, two datasets with different offsets given one reference traced grid produce mappers whose source-plane pixel edges are identical (0 of N differ); with one dataset the mapper is bit-identical to today's; and a `shared_preloads` factor graph of two offset exposures on a rectangular mesh reconstructs on the same pixels, which it does not today.
Review-minutes: 30
Unattended: ready
Lane: any
Epic: joint-inversion
Phase: 7b
Filed: 2026-12-11
Issued: 2026-12-23

Issue: https://github.com/PyAutoLabs/PyAutoArray/issues/779

A follow-up found by phase 0 of the `joint-inversion` epic (design note D7,
https://github.com/PyAutoLabs/PyAutoArray/issues/733#issuecomment-7626706949;
proposal P5, accepted by the human on 2026-12-11). Needed before phase 8;
phases 1–4 cover the Delaunay family only.

## Why

Only the Delaunay family can be built onto a mesh it is given. Rectangular
meshes ignore a preloaded `source_plane_mesh_grid`: their source-plane extent
is the overlay of the dataset's **own** relocated traced data grid
(`rectangular_rtu_adapt_density.py:267-290`) and the adaptive CDF is built
from the dataset's own `data_grid` (`interpolator/rectangular.py:626-703`).
So a joint inversion cannot use them (its rule R5 needs every mapper on one
mesh), and today's `shared_preloads=True` does not share rectangular meshes
between exposures although the examples imply it does.

## Scope

- Give the rectangular meshes a mesh-defining grid input.
  `adaptive_rectangular_mappings_weights_via_interpolation_from` already
  separates the grid that defines the transform (`data_grid`) from the points
  that are mapped (`data_grid_over_sampled`): the reference dataset's traced
  grid goes in the first, each dataset's own in the second.
- Carry the mesh-defining grid through `AbstractPreloads` and
  `TracerToInversion` the way the Delaunay mesh grid is carried.
- Make the joint inversion's mesh-identity check (R5.5) cover rectangular
  meshes.
- Correct the `shared_preloads` behaviour for rectangular meshes; this
  changes the numbers of non-lead factors and needs a release note.

## Out of scope

The Delaunay relocate-once fix (phase 1, design note D7b); the combined adapt
image (`joint_inversion_combined_adapt_image.md`); interferometer datacubes.

## Approved plan (human, chat 2026-12-23)

- The reference dataset builds the mesh once; every dataset uses it, for all five rectangular meshes. Data outside it moves to its edge.
- PyAutoGalaxy also changes: it holds the refusal. Issues: https://github.com/PyAutoLabs/PyAutoArray/issues/779, https://github.com/PyAutoLabs/PyAutoGalaxy/issues/908, https://github.com/PyAutoLabs/PyAutoLens/issues/974.
- The human accepted that `shared_preloads` factor graphs with rectangular meshes change: in the pilot by 3 to 10 in log evidence per non-lead exposure for the adaptive meshes, and by -160 and +336 for `RectangularUniform`.
- Pilot (three offset exposures): 0 of 50 edges differ between exposures, a joint fit of one dataset equals `FitImaging`, and JAX equals NumPy except for `RectangularBilinearAdaptImage` (0.014 joint, 0.0009 in a single fit today).
