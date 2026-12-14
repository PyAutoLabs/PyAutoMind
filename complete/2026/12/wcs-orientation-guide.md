New guide `scripts/guides/units/sky_orientation.py` in autolens_workspace and autogalaxy_workspace (mirrored; galaxy examples in the latter). It covers WCS basics and refusals, the north-up default and `orientation="native"`, the config line, `PYROWS`, `orientation="north_up"`, angles, `ell_comps` and shear, the MeasurementSet/CASA `UVW` visibility convention V = exp(+2πi(u·dRA + v·dDec)), the `convert` PA and east/north helpers, centres to RA/Dec, COOLEST, lenstronomy and herculens, and upgrading.

The worked example asserts that a source 2" east and 1" north lands at (y, x) = (+1, -2) from a north-up FITS loaded with the default, from the dirty image of MS-convention visibilities, from the helpers and, in the autolens guide, from the COOLEST export (phi = PA). Both scripts run on the released 2026.12.14.1 stack, normally and in test mode. The navigator catalogue was regenerated for both workspaces.

While authoring, the brief stated the visibility phase with a minus sign; the worker's check failed and it stopped. The library's documented and tclean-verified convention (PyAutoArray#735) is the plus sign, and the guide uses it. HowToLens/HowToGalaxy follow-up (sky_orientation phase 5) stays out of scope.

## Original prompt

# Workspace guide: sky orientation and WCS (north-up, one frame) for autolens_workspace and autogalaxy_workspace

Type: docs
Target: autolens_workspace
Repos:
- autolens_workspace
- autogalaxy_workspace
Themes:
- sky-orientation
- docs
Difficulty: medium
Autonomy: supervised
Priority: medium
Status: formalised
Consequence: judge
Lane: any
Epic: north-up-imaging-staged (left over at the epic's close, 2026-12-14; record `complete/2026/12/north-up-imaging-staged.md`)
Filed: 2026-12-14
Issued: 2026-12-14
Witness: one guide script per workspace (mirrored content: lens vs galaxy examples) runs in test mode, and its worked example shows the same source position from a north-up FITS image loaded with the default, from MeasurementSet-convention visibilities through the dirty image, and from `ag.convert.east_north_from` / `model_angle_from_pa`, all agreeing (as checked 2026-12-14: a source 2" east, 1" north lands at (y, x) = (+1, -2) in both).

## Why

Since 2026.12.14.1 every `.fits` image loads north-up by default (+y north, +x west, east to the left), matching the interferometer convention adopted in 2026.12.12.1 (PyAutoArray#735). Users have no single page explaining this. Piece B of the north-up epic promised "the WCS reader guide describes the one frame"; it was not written.

## Content (from `active/sky_orientation_euclid_dr1_and_library.md` phase 4, updated to the one frame)

- **WCS basics.** What a FITS WCS is: CRPIX, CRVAL and the CD matrix; the signs of CD1_1 and CD2_2; rotation and parity; reading any cutout's orientation; pixel (row, column) to (RA, Dec).
- **Conventions.**
  - (y, x) ordering and the arcsec grid centred on the image.
  - The default north-up load, the `orientation="native"` escape hatch and the `fits: default_orientation: native` config line.
  - `PYROWS='NATIVE'` files, and why a file with neither a WCS nor that card is refused.
  - Angles counter-clockwise from +x, and the ell_comps and shear components.
- **Interferometer.** The (u, v) MeasurementSet convention. Imaging and interferometer fits of the same lens report the same signs.
- **Converting results.** `ag.convert.model_angle_from_pa` / `pa_from_model_angle` (model angle = 90 + PA) and `east_north_from` / `yx_from_east_north`. Centres to RA/Dec.
- **Other codes.** COOLEST, lenstronomy (x mirrored: its x is the RA offset, east) and herculens, with links. Show on one example that the guide, the helpers and the COOLEST export agree.
- **Upgrading.** Re-run fits made with earlier versions; old datasets load with `orientation="native"`.

## Placement

Consult the Workspace Agent (`/workspace`) for the target folder, the sibling to mirror and the format. Scripts are the source; notebooks are generated as usual. Link the guide from each workspace's README / docs index. HowToLens / HowToGalaxy follow-up (sky_orientation phase 5) is out of scope here.
