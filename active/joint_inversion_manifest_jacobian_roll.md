# PyAutoReduce: record the per-frame local Jacobian and roll in the frames manifest

Type: feature
Target: PyAutoReduce
Repos:
- PyAutoReduce
Themes:
- reduce
- multi-band
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: a reduction of one HST target with `frame_products=True` writes, for every frame in `frames/manifest.json`, a `registration.jacobian_arcsec_per_px` (2×2, evaluated at `target_pixel` through the full distortion model) and a `registration.roll_deg` relative to the reference entry; `MANIFEST_VERSION` is 3; and a unit test shows the Jacobian reproduces `astropy.wcs` sky offsets on the cutout corners to better than 0.01 px.
Review-minutes: 20
Unattended: ready
Lane: any
Epic: joint-inversion
Phase: 1c
Filed: 2026-12-11
Issued: 2026-12-16
Issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/134

A follow-up found by phase 0 of the `joint-inversion` epic (design note D8,
https://github.com/PyAutoLabs/PyAutoArray/issues/733#issuecomment-7626706949).
One PR in @PyAutoReduce.

## Why

Joint inversions bring every exposure into one reference frame with
`aa.DatasetModel` (offset, rotation and, from phase 1b, a 2×2 linear map). The
frames manifest records `target_pixel` (through the full distortion model) and
a `registration` block with catalogue and phase-correlation residuals
(`package/frames.py:233-264`, `:305-376`), but **no roll and no Jacobian**,
and the cutout header keeps only the SIP WCS, which loses the ~0.1 px
lookup-table distortion (`package/frames.py:21-26`). So the transform cannot
be built from a frame product today without redoing the WCS work.

## Scope

- Add `registration.jacobian_arcsec_per_px`: the 2×2 Jacobian of sky tangent
  offsets (east, north, arcsec) with respect to native pixel offsets, at
  `target_pixel`, computed with the open HDUList through the same full
  distortion model `target_pixel` uses.
- Add `registration.roll_deg`: the frame's roll relative to the manifest's
  reference entry.
- Bump `MANIFEST_VERSION` to 3 and document both fields where the manifest is
  described.
- Test on one HST frame. With the Jacobian recorded, also report how much a
  rigid offset plus roll leaves across a cutout for HST (measured for Euclid
  VIS only so far, ledger finding E3).

## Out of scope

Consuming the fields (`aa.DatasetModel.from_wcs`, phase 1b); JWST; any change
to the cutout pixels.
