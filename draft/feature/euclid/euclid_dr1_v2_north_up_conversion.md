# euclid_dr1_v2: move the euclid pipeline to the north-up default and drop the native pin

Type: feature
Target: euclid
Repos:
- euclid_strong_lens_modeling_pipeline
Themes:
- euclid
- sky-orientation
Difficulty: large
Autonomy: supervised
Priority: medium
Status: formalised
Consequence: judge
Lane: any
Epic: euclid-dr1-v2 (first piece; the rest of v2's analysis enhancements are not filed yet)
Filed: 2026-12-14
Witness: with `fits: default_orientation` removed from `config/` and `hpc/config/`, a fresh fit of the simulated `euclid_dr1_like` lens and of the q1 lens loads north-up, its positions, mask centre and light centre land on the lens and arcs (overlay checked), `coolest.json` and `wcs.json` RA/Dec agree with the WCS to < 1 mas, and nothing is mirrored twice (no `[::-1]`/`flipud`/`-y` correction fires on north-up data).

## Why

PyAutoArray 2026.12.14.1 (PyAutoArray#745) made `.fits` image loads north-up by default (+y north, +x west). The euclid
pipeline was pinned to the old layout with `fits: default_orientation: native` (euclid#150, in `config/general.yaml` and
`hpc/config/general.yaml`), because DR1 v1 products are frozen in that frame.

Human ruling (2026-12-14): DR1 v1 stays as shipped. The next analysis is a new catalogue, **euclid_dr1_v2**, with many
enhancements and fresh fits, so backwards compatibility with v1 is given up: v2 runs north-up, its per-lens JSON is new
(not a modification of v1's), and the conversion questions below get asked once, at plan time, not per file.

## What v1 leaves behind (survey 2026-12-14, origin/main 55b4a2c)

Line numbers are from that commit; re-check before editing.

1. **Raw astropy reads that turn rows into (y, x) arcsec, all assuming row 0 = +y:**
   - `util.py`: 1472-1481 (lens-flux peak gives `mask_centre`), 1637-1663 (positions from `source_flux`, VIS noise and `lens_flux`), 57 `_pixel_to_arcsec`.
   - `positions_finder.py` 466-537 (numpy copies of library centring).
   - `preprocess/segmentation.py`: 59-81, 270-298 (`write_positions`), 522-562 diagnostics. The RGB at 377 is north-up, so it is already mirrored against VIS.
   - `scripts/tools/positions_gate.py` 192-250, `positions_finder_witness.py` 248-265.
   - `render_north_up.py` 389-394 (`flipud`), and `add_fits_wcs.py` 17-19, 68, 97 (row offset assumes native order).
2. **`from_fits` calls, none passing `orientation=`:**
   - `util.py`: 1456, 1515, 1595.
   - `scripts/mge_lens_only.py`, `scripts/lens_model_waveband.py`, `hpc/template.py:143`.
   - `tools/extra_galaxies_*_gui.py`, `tools/psf_size.py`.
3. **Frame corrections that assume native loads:**
   - `scripts/tools/sky_frame.py`: `native_is_mirrored` decides from the CD matrix alone; `plus_y_north_from` and `east_north_from` hard-code native.
   - `util.py:1299-1303` (COOLEST mirror whenever a WCS exists) and `regenerate_coolest.py:158, 219`.
   - `util.py:1039-1209` `wcs_dict_from` (docstring says +y south).
   - `render_north_up.py` 130-235, 425-427, 604.
   - `csv_snapshot/sky_columns.py` 48, 96-132.
   - `catalogue/scripts/witt_wynne_util.py` 75-81, 385-396.
   - Text and cards:
     - the `SKYFRAME` / `DEFLNOTE` cards in `add_fits_wcs.py:56`;
     - the README text in `build_wcs_package.py:427-429`;
     - the `positions_finder.py:62-66` docstring.
4. **Per-lens coordinate files, all +y south:**
   - `positions.json`, `positions_meta.json` and `info.json` `mask_centre`.
   - `extra_galaxies_centres.json`.
   - `files/wcs.json` `*_y_arcsec`.
   - Mass maps and `model.fits`.
5. **Committed FITS:**
   - `dataset/q1_walsmley/...`: the BGSUB HDUs carry a north-up WCS. The PSF and RMS HDUs and `mask_extra_galaxies.fits` have neither a WCS nor `PYROWS`, so they would be refused.
   - `workflow/fits/{hi_0.fits.fits, vis.fits}`: no WCS and no card.
   - `dataset/simulated/euclid_dr1_like/`: every file carries `PYROWS=NATIVE` (euclid#151), but its BGSUB HDUs also have a north-up WCS that does not describe the rows.
6. **Tests that encode native:**
   - `test_add_fits_wcs`, `test_coolest_output` 274-308, `test_regenerate_coolest`, `test_sky_frame`.
   - `test_render_north_up`, `test_sky_orientation`, `test_wcs_dict` 378-400, `test_sky_columns`.
   - `test_util` 505-531, `test_positions_gate:278`, `test_positions_finder:445`, `test_rewrite_positions`.

**Riskiest spots:**
- **Double correction.** These all decide from the CD matrix, not from how the data was loaded, so they would mirror north-up data a second time: the COOLEST mirror, `regenerate_coolest`, `render_north_up`'s `flipud`, and the `sky_columns`/`witt_wynne` negations.
- **Silent mismatch.** The raw-read peaks would stay in FITS row order while `Imaging.from_fits` turns north-up, so mask centres, positions and light centres would be y-mirrored against the data with no error. They agree only near y = 0.

## Plan (phases; each one its own PR, none started)

1. **One frame helper, used everywhere.** Add `frame.py` (or extend `sky_frame.py`) with one function that reads a FITS
   HDU the way the library does: `Array2D.from_fits` with the project's orientation, or `autoarray` orientation utilities.
   Route every raw astropy read in item 1 through it, so peaks, positions and light centres come out in the same frame as
   the loaded dataset. Keep `positions_finder`'s numpy centring identical to `dataset_centre`.
   Witness: on `euclid_dr1_like`, the old and new paths give identical (y, x) under the native pin (a pure refactor).
2. **Frame-aware corrections.** Make the COOLEST mirror, `wcs_dict_from`, `render_north_up`, `sky_columns`,
   `witt_wynne_util` and `sky_frame.py` take the dataset's resolved frame (`sky_frame` on the dataset or mask) instead of
   inferring "mirrored" from the CD matrix. A north-up dataset means no mirror. Update the cards and README text to say
   which frame they describe.
   Witness: under the pin, output is byte-identical to today. A north-up load of the same lens gives the same RA/Dec,
   PA and COOLEST values.
3. **Data.**
   - Stamp or fix the committed FITS:
     - q1 PSF and RMS: `PYROWS=NATIVE` is wrong for data rows, so give the image HDUs their WCS and decide the PSF/RMS frame explicitly.
     - `mask_extra_galaxies` and `workflow/fits`.
   - Decide whether the simulator writes north-up FITS with a WCS that describes the rows, or keeps memory order plus `PYROWS` and drops the misleading north-up WCS.
   - Regenerate `tests/fixtures/positions_gate/*` in the new frame.
   - Positions, mask centres and extra-galaxy centres for v2 are **generated fresh** by v2 preprocessing (phase 1 code), never by rewriting v1's JSON.
4. **Remove the pin.** Delete `fits: default_orientation: native` from `config/general.yaml` and
   `hpc/config/general.yaml`. Update the native-encoding tests (item 6) to the north-up frame. Full suite plus a
   north-up smoke fit of `euclid_dr1_like` and q1, with a position/mask overlay checked by eye.
5. **v2 catalogue conventions.**
   - Document the v2 frame in `docs/sky_orientation/conventions.md`: north-up, east-left, `pixel_wcs` describes the loaded rows.
   - Give v2 its own catalogue version and CHANGELOG entry.
   - Release tooling (`package_release.py`, `merge_catalogue.py`, `build_wcs_package.py`, `north_up_catalogue_tree.py`) keeps copying per-lens JSON byte-identical, but within v2 only, never mixing v1 and v2 files.
   - The v1 catalogue stays frozen and documented as +y south.

## Rules

- **WCS-bearing JSON hard rule** (`active/sky_orientation_euclid_dr1_and_library.md`): v1 files are never modified.
  v2 writes new files. Any tool that would touch a v1 JSON stops and asks.
- **No v1 refits.** v2's fits are new runs (RAL CPU arrays, `ral` partition only) once this lands, as part of the v2
  analysis.
- Phases 1-2 are pure refactors under the pin and can merge early. Phase 4 (pin removal) lands only when 1-3 are done.

## Links

- PyAutoArray#745 / `complete/2026/12/north-up-b-default-switch.md`: the library switch, the euclid pin (euclid#150) and the simulator stamp (euclid#151).
- Epic `complete/2026/12/north-up-imaging-staged.md` piece B ("DR1 products stay frozen").
- `active/sky_orientation_euclid_dr1_and_library.md`: v1 sky-frame work and the JSON hard rule.
