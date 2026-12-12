Phase 1b of the `data-reduction` epic (PyAutoReduce#103), merged 2026-12-12.

- PyAutoReduce#105 (8565943): `docs/design/fits_contract.md` (mosaics north-up east-left, PYROWS
  never written by PyAutoReduce, frame products declared by header WCS + joint-inversion 1c manifest
  Jacobian/roll), `autoreduce/package/frame_facts.py`, `sky_frame` in `reduction.json`,
  `test_fits_contract.py` (24 pass, 3 strict xfail). Also fixed main's red `TestFinalScaleResolution`
  stub list (red since 2026-12-08).
- autoreduce_workspace#13 (c7063fb): `scripts/guides/fits_contract.py` with the `orientation="wcs"`
  load check (compact source recovered to well under a pixel on `j0252+0039_f390w`); PyAutoNerves +
  PyAutoArray from source in smoke CI.
- Adapters: ACS/UVIS/IR and NIRCam conform; Legacy Surveys and Pan-STARRS conform in practice
  (pass-through); NIRC2 does not (filed `draft/bug/autoreduce/pyautoreduce_keck_nirc2_mosaics_are_not_north.md`,
  phase 6); SDSS keeps the survey frame (colour context only, human 2026-12-12); Keck frame products
  write no header WCS (phase 6c).
- North-up epic ledger cites the contract (Mind 09a650aa1).

## Original prompt

# Data reduction phase 1b: PyAutoReduce FITS output standard, linked to the north-up imaging epic

Type: feature
Target: PyAutoReduce
Repos:
- PyAutoReduce
- autoreduce_workspace
Themes:
- reduce
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: the PyAutoReduce conformance test passes for ACS, WFC3/UVIS and WFC3/IR mosaics; the downstream test in autoreduce_workspace loads one with `orientation="wcs"` without a refusal and recovers the known star position to within a pixel; the PyAutoReduce contract doc and the north-up epic ledger (`active/north_up_imaging_staged.md`) cite each other.
Review-minutes: 20
Unattended: ready
Lane: any
Epic: data-reduction
Phase: 1b
Filed: 2026-12-12
Issued: 2026-12-12

Phase 1b of the `data-reduction` epic (ledger:
`draft/feature/autoreduce/data_reduction_epic.md`), rule R8: FITS products
follow the north-up imaging epic's contract. Library first: PyAutoReduce,
then autoreduce_workspace (which holds the downstream load test, R2 amended
2026-12-12).

## Why

The human, 2026-12-12: "also link it to the Euclid DR1 FITS library epic on
going to ensure .fits standards are part of PyAutoReduce". That epic is
`north-up-imaging-staged` (`active/north_up_imaging_staged.md`,
PyAutoArray#737; PyAutoNerves#226, PyAutoArray#740 and #741 shipped; typed
writers re-filed as `draft/feature/autoarray/north_up_typed_writers.md`),
which grew out of `active/sky_orientation_euclid_dr1_and_library.md`.

PyAutoReduce is the producer of the real-data FITS that the north-up epic's
`orientation="wcs"` import consumes. That import resolves the frame from the
WCS and refuses ambiguous files (rotated WCS, east-positive columns, no WCS).
PyAutoReduce has no written FITS contract today, and its individual-exposure
frame products (`frame_products=True`) are in the detector frame, which the
WCS import refuses by design.

Coordinates with `joint-inversion` phase 1c
(`draft/feature/autoreduce/joint_inversion_manifest_jacobian_roll.md`: the
per-frame Jacobian and roll in the frames manifest), which stays in that
epic.

## Scope

- Write down PyAutoReduce's FITS contract in one design doc and one
  workspace guide, in the north-up epic's terms: every mosaic product
  (`data.fits`, `noise_map.fits`, and the PSFs where a frame applies) is
  north-up, east-left with a complete WCS (CD1_1 < 0, CD2_2 > 0, no
  rotation), identical across the HDUs of one dataset, with units and pixel
  scale recorded.
- State what PyAutoReduce does about the `PYROWS` card. It is PyAutoArray's
  record of its own writers; an external producer should not stamp it unless
  the north-up epic's contract says otherwise. Decide against that ledger and
  record why.
- Individual-exposure products are in the detector frame (rotated, possibly
  flipped, non-square pixels: 0.1357" x 0.1214" for WFC3/IR), which the WCS
  import refuses by design. Define how frame products declare their frame so
  the consumer never guesses: the frames manifest Jacobian and roll
  (joint-inversion 1c) plus the header WCS. Agree the consumer side with the
  north-up epic rather than inventing a second convention.
- A known-answer conformance test in PyAutoReduce, pure astropy: a star at a
  known RA/Dec lands on the expected pixel, north is up, east is left, for
  every product type and every adapter that writes mosaics. PyAutoReduce does
  not import autoarray to do this (rule R2).
- A downstream test in `autoreduce_workspace` (R2 amended 2026-12-12: the
  workspace may use autoarray) that loads a reduced product with
  `aa.Imaging.from_fits(..., orientation="wcs")` and asserts the same known
  answer.
- Record the frame facts in `reduction.json` and show them in `reduction.md`
  (phase 5).
- Cover the legacy trap from B's handoff
  (`Science/development/reduce_hst_f160w/wiki/project/handoff_pyautoreduce.md`):
  legacy SLACS datasets are `rot90(north_up, 3)` (the legacy F160W is a
  free-angle affine); the guide says how to recognise them. The north-up
  epic's phase 4 dataset audit lists slacs1430 and cosmos_web_ring:
  cross-reference it.
- The reciprocal "Linked epics" line in `active/north_up_imaging_staged.md`
  naming this phase as the producer side of its contract was added when the
  epic was filed (2026-12-12); keep it current if this phase changes the
  contract's shape.

## Out of scope

- Changes to PyAutoArray's import or writers (the north-up epic owns them).
- The Jacobian and roll fields themselves (joint-inversion 1c).
- Euclid products.

## Dependencies

None inside the epic; independent of phases 0, 1, 2, 3 and 4. The
`reduction.md` display lands with phase 5; phase 6c aligns the WFC3/IR
exposure-level product with this contract. Coordinate with the north-up
epic's ledger and with joint-inversion 1c. Rulings D1-D3 do not affect it.

## Evidence

- `active/north_up_imaging_staged.md` (target frame, phase 1 import
  behaviour, phase 4 dataset audit).
- `Science/scratch/plus_y_north_research_2026-12/` (north-up research
  evidence).
- B's handoff file above (legacy `rot90` trap).
- `draft/feature/autoreduce/joint_inversion_manifest_jacobian_roll.md`.
