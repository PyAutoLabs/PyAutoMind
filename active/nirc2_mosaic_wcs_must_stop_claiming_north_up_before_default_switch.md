# NIRC2 mosaics must stop claiming north-up before the north-up default switch

Type: bug
Target: PyAutoReduce
Repos:
- PyAutoReduce
- autoreduce_workspace
Themes:
- reduce
- orientation
Difficulty: small
Autonomy: supervised
Priority: high
Status: active
Consequence: judge
Witness: a NIRC2 narrow reduction's data.fits/noise_map.fits carry a WCS whose celestial matrix matches the pixels' real orientation (rotator angle applied to the label, pixels unchanged); PyAutoArray's orientation="wcs" import refuses it as rotated, and orientation="native" loads it as today.
Lane: wsl-data
Epic: data-reduction
Filed: 2026-12-13
Issued: 2026-12-14
Issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/123

## Why

The north-up imaging epic (PyAutoMind `active/north_up_imaging_staged.md`, task B) will make
FITS image loads resolve orientation from the WCS **by default**. PyAutoReduce's NIRC2 mosaics
(`autoreduce/drizzle/nirc2_combine.py:198-199`) write a north-up, east-left TAN WCS over pixels left
in the detector orientation (rotator angle ROTPOSN/INSTANGL not applied). This is known deviation 1
in `docs/design/fits_contract.md` (PyAutoReduce#103). Today only an explicit `orientation="wcs"`
load is fooled; after B every default load would silently treat the mosaic as north-up and mirror
or rotate the lens. **This must ship before B.**

## Scope

- Write an honest WCS label: the celestial matrix built from the rotator angle (PA from
  ROTPOSN/INSTANGL with the NIRC2 narrow-camera offset), pixels unchanged. A rotated WCS is refused
  by the default load, so users get an error instead of a mirrored image, and `orientation="native"`
  keeps working. Record the PA source in `reduction.json` `sky_frame`.
- If the PA cannot be derived reliably, write no celestial WCS claim at all and record why (and
  check what B decides for card-less files with no WCS; see the north-up epic).
- Keep `pixels_follow_wcs` / `conforms` honest; flip the NIRC2 `xfail(strict=True)` cases in
  `test_autoreduce/test_fits_contract.py` accordingly; update the contract's known-deviations text.
- Workspace: `scripts/keck_nirc2/start_here.py:430-450` already loads `native` when
  `sky_frame.conforms` is false; keep that, and check `guides/fits_contract.py:321-323`.
- The real fix (resample north-up using the rotator angle; changes pixels; needs astrometric-parity
  numbers) stays a separate, later task.

## Evidence

North-up impact check of 2026-12-13 (data-reduction session): question 2 of the north-up epic's
cross-epic check. `docs/design/fits_contract.md:74-83`, `autoreduce/package/frame_facts.py:204-214`.
