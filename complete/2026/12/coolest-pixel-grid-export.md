## coolest-pixel-grid-export
- issue: https://github.com/PyAutoLabs/PyAutoLens/issues/950
- completed: 2026-12-21
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/951 (merged af2a5cfac5)
- workspace-pr: https://github.com/PyAutoLabs/euclid_strong_lens_modeling_pipeline/pull/157 (merged b36e8efb7b)
- workspace-pr: https://github.com/PyAutoLabs/autolens_workspace/pull/759 (merged 6a02ccc3ab)
- approved: shift brief 2026-12-21-pm (decision-taken); merged by human /prm ("Merge all green") 2026-12-21
- heart: Heart RED (release validation FAILED, stage integrate) acknowledged at launch; freeze clear at merge
- summary: COOLEST export of MGE lens light and pixelized sources as pixel grids (PyAutoLens), files/coolest.json carries the full model as COOLEST pixel grids (euclid pipeline), and a COOLEST guide section on pixel-grid exports (autolens_workspace). Review FINDINGS fixed then CLEAN; witness held; CI GREEN (euclid smoke leg skipped by its workflow).

## Original prompt

# COOLEST: export MGE lens light and pixelized sources as pixel grids

Type: feature
Target: PyAutoLens
Repos:
- PyAutoLens
- euclid_strong_lens_modeling_pipeline
Themes:
- coolest
- interop
- euclid
Difficulty: medium
Autonomy: supervised
Priority: medium
Status: draft
Consequence: glance
Witness: For a DR1 fit with a `Basis` MGE lens light and a Delaunay source, `to_coolest` writes the lens light as a `PixelatedRegularGrid` light profile (FITS beside the JSON, `fits_path` set, `check_external_files` honoured) and the source reconstruction as an `IrregularGrid`, `meta.skipped_profiles` no longer lists either, and `from_coolest` round-trips both back to `al.Galaxy` objects or the guide's new grid-export section states which is one-way.
Review-minutes: 3
Lane: any
Filed: 2026-09-16

Follow-up to `coolest_observation_grid_and_euclid_output.md`, which made `to_coolest` skip
and record components COOLEST has no analytic profile for. The Euclid DR1 fits use an MGE
(`Basis` of Gaussians) for the lens light and a Delaunay pixelized source, so today their
COOLEST templates carry the mass model and Sersic light only, with the rest listed under
`meta.skipped_profiles`.

## Scope

- `Basis` lens light → evaluate the fitted MGE on the observation grid and export it as a
  COOLEST `PixelatedRegularGrid` light profile (FITS file beside the JSON, `fits_path` set,
  `check_external_files` honoured).
- Pixelized source (Delaunay / Voronoi / rectangular mesh) → export the source-plane
  reconstruction as a COOLEST `IrregularGrid` (or `PixelatedRegularGrid` for rectangular
  meshes) light profile of the source entity.
- `from_coolest` round-trips both back to `al.Galaxy` objects where a PyAutoLens
  equivalent exists; otherwise documents the one-way export.
- The Euclid pipeline's `files/coolest.json` then carries the full model; the
  `skipped_profiles` record stays for anything still unsupported.
- Guide `scripts/guides/coolest_interop.py`: a section on the grid exports.
