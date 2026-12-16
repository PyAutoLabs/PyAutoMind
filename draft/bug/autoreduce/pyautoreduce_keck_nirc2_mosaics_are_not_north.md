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

## First astrometric numbers (2026-12-16, data-reduction phase 6 session)

The rotator angle was checked against Gaia DR3 on eight public KOA frames of M5, M92 and M15
(rotator 0, 45 and 90 degrees; 9 to 21 stars each; 4 to 5 mas residuals):

- Parity and direction of rotation of the #123 label are right.
- The angle is not. After 2015 the label is off by -0.66 degrees on average (-0.61 to -0.74, seven
  frames): the offset that fits is about -0.40, where the code adds +0.262. The one earlier frame
  fits -0.256, the published 0.252 with its sign reversed.
- The distortion correction does not explain it (on, off and reversed all agree).
- Explained by the literature: the offset is subtracted (arXiv:2607.28720, arXiv:2612.13874), and
  2019-2022 data carry a further 0.118 degrees relative to Service et al. 2016 (arXiv:2512.05191,
  appendix A). Together -0.380; measured -0.37 to -0.40. When the extra turn began, between 2015 and 2019, is not known.
- The angle is fixed in PyAutoReduce#146 (issue 145), open 2026-12-16. Merge it before any north-up
  resampling, which would bake the error into the pixels. What is left here: resampling, and CRVAL.
- Header pointing was 2 to 9 arcsec off, so CRVAL must come from sources in the field.

Table, limits and the one-off solver: laptop `Science/scratch/keck_nirc2_orientation_2026-12-16/`.

The human had no view on the offset (2026-12-16), so it needs only a yes to the recommendation. Also open: what CRVAL is tied to in a 10 arcsec field with no
catalogue star.

<!-- formalised by the Intake (Conception) Agent on 2026-12-12 from file:/tmp/claude-1000/-home-jammy-Code-PyAutoLabs/023a84ab-0df3-4ef6-8b1a-35839f47e92b/scratchpad/intake/nirc2.md -->
