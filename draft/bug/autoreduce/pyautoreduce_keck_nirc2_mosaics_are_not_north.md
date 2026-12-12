# PyAutoReduce: Keck NIRC2 mosaics are not north-up although their header says so

Type: bug
Target: PyAutoReduce
Repos:
- PyAutoReduce
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Epic: data-reduction
Phase: 6
Consequence: judge
Witness: a NIRC2 narrow reduction's `data.fits` puts a known star at its catalogue RA/Dec to within one pixel through the header WCS, `aa.Imaging.from_fits(..., orientation="wcs")` loads it, and the strict xfail for NIRC2 in `test_autoreduce/test_fits_contract.py` becomes a pass.
Review-minutes: 9
Unattended: ready
Lane: wsl-data

Found by phase 1b of the `data-reduction` epic (PyAutoReduce#103, PR #105); filed on the human's
go (2026-12-12), placed with the phase 6 route promotions.

`nirc2_narrow` mosaics write CD = diag(-s, +s) with CRVAL (the target) placed at the grid centre,
over pixels that stay in the detector orientation: the rotator angle (ROTPOSN / INSTANGL) is never
applied. So the header claims north-up, east-left and `orientation="wcs"` would accept the file and
treat it as north-up when it is not. CRVAL at the grid centre is also an assumption (a few pixels
off in the conformance test even when the detector is aligned with north).

Fix: resample the combined NIRC2 frame (or each frame before combining) by the rotator angle onto
a north-up grid, and derive CRVAL from the astrometry rather than the grid centre. This changes the
pixels, so it is not a header-only correction. Until then `reduction.json` records
`sky_frame.pixels_follow_wcs: false`, `conforms: false` with a caveat.

Evidence: `docs/design/fits_contract.md` (non-conforming products), `test_autoreduce/test_fits_contract.py`
(NIRC2 strict xfail), the finding comment on PyAutoReduce#103. Related: Keck frame products write no
header WCS at all (deferred to phase 6c by the contract doc).

<!-- formalised by the Intake (Conception) Agent on 2026-12-12 from file:/tmp/claude-1000/-home-jammy-Code-PyAutoLabs/023a84ab-0df3-4ef6-8b1a-35839f47e92b/scratchpad/intake/nirc2.md -->
