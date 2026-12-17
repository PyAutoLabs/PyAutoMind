# frames-manifest-pixel-scales

- issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/149
- completed: 2026-12-17
- library-pr: https://github.com/PyAutoLabs/PyAutoReduce/pull/150

Each entry of `frames/manifest.json` (now version 6) carries `pixel_scales_arcsec` ([y, x]) and
`pixel_axes_angle_deg`, both derived from `registration.jacobian_arcsec_per_px` and null for Keck.
`native_scale` is labelled nominal and not for loading a dataset.

Largest position error within 2.5" of the lens, one scale against a scale per axis: WFC3/IR 0.14" and
0.007"; ACS/WFC 0.17" and 0.12" (the skew remains, so ACS needs the full Jacobian). The table for every
instrument is in `docs/design/fits_contract.md`. The NIRCam and NIRC2 numbers come from published
geometry, not a real exposure.

`docs/design/wfc3.md` now marks the July finding of 230 zero-weight pixels as not reproduced.

Follow-up: the workspace scripts that load exposures, in `autoreduce_workspace`.

## Original prompt

# PyAutoReduce: per-exposure (y, x) pixel scales in the frames manifest

Type: feature
Target: PyAutoReduce
Repos:
- PyAutoReduce
Themes:
- reduce
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: on the cached SLACS J0252+0039 exposures, `frames/manifest.json` gives `pixel_scales_arcsec` of about [0.1214, 0.1357] for WFC3/IR and an axis angle of about 85 degrees for ACS; a unit test fails if the two scales are swapped.
Review-minutes: 10
Issued: 2026-12-17

Found on 2026-12-17 while finishing the F160W write-up (autoreduce_workspace#28). WFC3/IR pixels
measure 0.1214" (y) by 0.1357" (x) on slacs0252+0039. Loading an exposure with one scale of 0.128"
puts positions within 2.5" of the lens wrong by up to 0.141"; with a scale per axis, 0.007".

1. `autoreduce/package/frames.py`: each entry of `frames/manifest.json` carries the exposure's
   (y, x) pixel scales in arcsec, derived from `registration.jacobian_arcsec_per_px`. Say in the
   manifest that the single `native_scale` is nominal and not for loading a dataset. Add a test and
   bump the manifest version.
2. Check how far from square the ACS/WFC, WFC3/UVIS, NIRCam and NIRC2 exposure pixels are, and
   whether the workspace's `hst_acs/individual.py` and `jwst_nircam/individual.py` mislead by
   loading with `native_scale`. Report; propose workspace edits only if they matter.
3. `docs/design/wfc3.md`, "Integration finding — IR pixfrac/coverage (2026-07-08)": the claim of 230
   zero-weight pixels at pixfrac 0.8 does not reproduce on main. Mark it so, with the numbers.

Added with the approved plan: `pixel_axes_angle_deg` per entry, because ACS and WFC3/UVIS pixels are
skewed and a scale per axis does not describe them.

Out of scope: the full linear map in the modelling libraries
(`draft/feature/autoarray/joint_inversion_p1b_dataset_model_linear_map.md`).
