The PyAutoReduce design doc and the autoreduce_workspace guides now describe north-up (`orientation="wcs"`) as PyAutoArray's default `.fits` load since 2026.12.14.1. Mosaic loads keep `orientation="wcs"` explicit with a comment, so the scripts also work with the `fits: default_orientation: native` config option. Frame products, NIRC2 and standalone PSF kernels load with an explicit `orientation="native"`, and the standalone-kernel refusal rule is documented. The two autolens_workspace_test reduce_parity scripts were refused by the new default (WCS-less, card-less files), so they now pin `orientation="native"` and compare both reductions in on-disk rows.

Verified: `guides/fits_contract.py` runs (synthetic and real j0252 sections); the legacy slacs1430 load is refused without the pin and loads with it. The full parity fits were not run (archive data not on the laptop).

Shared PyAutoReduce and autoreduce_workspace with stdpsf-ivm-sky (human 2026-12-14); no overlapping hunks.

## Original prompt

# Update PyAutoReduce and autoreduce_workspace orientation wording when the north-up default ships

Type: docs
Target: autoreduce_workspace
Repos:
- PyAutoReduce
- autoreduce_workspace
Themes:
- reduce
- orientation
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: glance
Witness: no PyAutoReduce doc or workspace guide says the default load is "native"; mosaic loads in the guides either drop the now-default orientation="wcs" or keep it with a comment that it is the default; frame-product and NIRC2 loads keep an explicit orientation="native".
Lane: wsl-data
Epic: data-reduction
Filed: 2026-12-13
Issued: 2026-12-14

North-up task B shipped in 2026.12.14.1 (record `complete/2026/12/north-up-b-default-switch.md`) without this, so the wording is stale now: do it next.
Today every mosaic load in the workspace passes `orientation="wcs"` explicitly, so nothing breaks;
only text describing the default goes stale.

## Scope

- `autoreduce_workspace/scripts/guides/fits_contract.py:158-164` ("The default `orientation="native"`
  keeps the rows as they are on disk ... the mirror image the contract exists to prevent"): rewrite for
  the new default; keep the demonstration of the native load as the escape hatch.
- `scripts/guides/fits_contract.py:10-13, 27, 80, 160, 194, 245, 271, 323, 331`,
  `scripts/guides/output_contract.py:38, 387, 407`, `scripts/guides/README.md:20`, and the
  `orientation="wcs"` loads in `scripts/start_here.py:378-383`, `scripts/hst_acs/start_here.py:357-382`,
  `scripts/hst_wfc3_ir/start_here.py:290-311`, `scripts/hst_wfc3_uvis/start_here.py:284-308`,
  `scripts/jwst_nircam/start_here.py:409-414`, `scripts/jwst_nircam/multi_band.py:269-274`:
  decide keep-explicit vs rely-on-default (recommend keeping it explicit with a "this is the default"
  comment, so the scripts also work with the user's "native" config option on).
- Keep explicit `orientation="native"` for frame products (`scripts/hst_acs/individual.py:386`,
  `scripts/jwst_nircam/individual.py:309`) and NIRC2 (`scripts/keck_nirc2/start_here.py:448`): under
  B with the config option off, a frame product's rotated SIP WCS is refused by the default load.
- PyAutoReduce `docs/design/fits_contract.md:7, 13, 55-56, 82, 134`: describe the default, not the opt-in.
- The PSF kernels (`psf.fits`, `psf_full.fits`) carry no WCS and no PYROWS; inside
  `Imaging.from_fits` they follow the data's row order, but a standalone kernel load falls under B's
  card-less rule. Document whichever rule B adopts.
- autolens_workspace_test `scripts/imaging/data_preparation/reduce_parity/{slacs1430_parity_fit,b1938_lens_fit}.py`
  load PyAutoReduce products with the default orientation (lines 122); after B they flip. They are
  archive-data scripts outside the test install; re-check their masks/centres when B lands.
