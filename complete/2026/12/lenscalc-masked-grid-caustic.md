## lenscalc-masked-grid-caustic
- completed: 2026-12-24
- library-pr: https://github.com/PyAutoLabs/PyAutoArray/pull/786 (merged 017b8bfdcc)
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/922 (merged 620e978078)
- approved: cloud Growth run of 12 bugs, launched by the human 2026-12-24; merged on the human's message "merge the green PRs in the right order"
- review: by the orchestrating session, not a separate review agent; CI green. Before merging, the 15 PRs of the run were merged together and all four library suites run: PyAutoArray, PyAutoGalaxy (3791) and PyAutoLens (1657) passed with no failure; PyAutoFit had only the 18 failures main has in that container. The merged mains equal the tested trees.
- pending-release: PyAutoArray@https://github.com/PyAutoLabs/PyAutoArray/pull/786
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/922
- summary: Grid2DContour uses the origin of its grid, so critical curves and caustics are right for masks not centred on (0, 0). **Past caustic shapes from off-centre masks change** (ellipticity was 1.24 to 1.32 times too large for a mask 1-2 pixels off centre). Einstein radii are unchanged. Release note needed. PyAutoGalaxy#922 is the test. Not confirmed on the original euclid fit, whose data were not available. Follow-up filed: evaluation_grid_ignores_the_grids_own_origin.

## Original prompt

# LensCalc tangential caustic on a masked grid differs ~27 % in ellipticity from every unmasked grid

Type: bug
Target: autogalaxy
Repos:
- PyAutoGalaxy
- PyAutoLens
Themes:
- caustics
- lens-calc
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: draft
Consequence: glance
Witness: On a simulated SIE with a circular mask, `tangential_caustic_list_from` semi-axes on the masked grid match the unmasked-grid answer to 1e-3 (unit test), or `LensCalc` refuses with a named warning when the critical curve is not enclosed by the mask; the Zoom2D-extent vs contour-clipping bisection result is recorded in the PR.
Review-minutes: 3
Lane: wsl-data
Filed: 2026-09-17

## Original request (verbatim)

> (found while building the Witt–Wynne catalogue producer, euclid_strong_lens_modeling_pipeline#84)
> `LensCalc`'s `evaluation_grid` decorator rebuilds from `aa.Zoom2D(mask=grid.mask)`, and the
> masked DR1 grid gives caustic semi-axes ~27 % off the converged answer (`Tile102005065`:
> e=0.1267 masked vs e=0.1009 from 67×67@0.1", 100×100@0.1", 200×200@0.05", 300×300@0.02" and
> 400×400@0.01" — all unmasked grids agree to 1e-3). `b` and PA are unaffected (<0.15°).
> A masked grid silently yields a different caustic from every unmasked one.

## Context

- Witness: the euclid pipeline's `initial_lens_model/vis_pix` max-likelihood tracer for
  `Tile102005065RA0135279431487DECNEG0701599765928` (science clone
  `/mnt/c/Users/Jammy/Science/euclid_dr1_prelim/output/dr1_prelim_grade_ab`), `dataset.grid`
  (circular mask, radius 3.5") vs `al.Grid2D.uniform(shape_native=dataset.data.shape_native,
  pixel_scales=dataset.pixel_scales)`; compare `tangential_caustic_list_from` semi-axes.
- The pipeline producer (`catalogue/scripts/witt_wynne.py`) works around it by projecting on the
  unmasked uniform grid; the workaround and the numbers are documented in
  `euclid_strong_lens_modeling_pipeline/docs/witt_wynne.md`.
- Suspects: the Zoom2D extent/resolution chosen from a masked grid, or the critical-curve
  contour being clipped by the mask boundary before mapping to the source plane.

## Deliverables

1. Reproduce on a simulated SIE with a circular mask; bisect Zoom2D extent vs contour clipping.
2. Fix or document: either the caustic on a masked grid converges to the unmasked one, or
   `LensCalc` raises/warns when the critical curve is not enclosed by the mask.
3. Unit test pinning masked vs unmasked caustic semi-axes to 1e-3.
