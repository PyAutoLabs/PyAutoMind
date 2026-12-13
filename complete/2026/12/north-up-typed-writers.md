North-up imaging stage 1, phase 1 remainder: typed FITS writers. `PYROWS='NATIVE'` is now written only on HDUs whose rows the library knows are in its own order (row 0 = +y). A `"native"` load of another tool's card-less FITS, written back out, carries no card, so a later `"north_up"` load flips it to the known answer instead of refusing.

Shipped:
- PyAutoNerves#227: `rows_native` (bool or per-HDU list) on `hdu_list_for_output_from` / `output_to_fits`; per-HDU header copies; `PYROWS` reserved in `header_dict` (incl. `HIERARCH` spellings).
- PyAutoArray#743: computed `Header.rows_native` (true when orientation resolved, library-built, or source carded); `Mask2D.rows_native` (constructor arg, survives dict and pytree round trips); `orientation.rows_native_from`; typed `aa.output_to_fits`; headers carried through `apply_mask`, noise scaling and the small-datasets cap; per-component flags in `fits_imaging`; floors raised.
- PyAutoGalaxy#848: `fits_array`, analysis caches, fit/galaxy/ellipse/adapt writers, adapt cache provenance per entry (restored on hit, conflict = miss), soft S/N maps keep provenance, aggregator reads per-extension cards; `ag.output_to_fits` typed.
- PyAutoLens#923: analysis caches, tracer plots, twins provenance (`ObservationSetup.rows_native` in `setup.json`); `al.output_to_fits` typed.

Evidence: unit suites Nerves 399, Array 2828, Galaxy 2858 (+3 skipped), Lens 1344 (+1 xfailed); smoke 8/8 workspaces; PR CI green. Plan reviewed by Astra (9 findings, all folded in); code reviewed by Astra (findings 2, 3, 5, 6 fixed; 1 declined: twins mask follows the observation grid, which keeps data and mask registered; 4 declined: slim `Array2D` written 1D predates this change). Reviews in Science/scratch/north_up_typed_writers_astra_review/.

Release: Nerves -> Array -> Galaxy -> Lens; replace the `TODO(release)` dependency floors with the tagged versions.
Follow-up: draft/bug/autogalaxy/adapt_image_cache_always_misses_when_fits.md (adapt cache misses under `fits_are_zoomed`; unblocked now #848 merged).

- pending-release: PyAutoNerves@https://github.com/PyAutoLabs/PyAutoNerves/pull/227
- pending-release: PyAutoArray@https://github.com/PyAutoLabs/PyAutoArray/pull/743
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/848
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/923

## Original prompt

# North-up imaging: typed image and mask writers that declare their row order

Type: feature
Target: autoarray
Repos:
- @PyAutoArray
- @PyAutoNerves
- @PyAutoGalaxy
- @PyAutoLens
Themes:
- release
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: draft
Consequence: judge
Epic: active/north_up_imaging_staged.md (stage 1, phase 1 remainder)
Filed: 2026-12-12
Issued: 2026-12-13
Issue: https://github.com/PyAutoLabs/PyAutoArray/issues/742

Remainder of north-up stage 1 phase 1 (PyAutoArray#738, shipped 2026-12-12 as PyAutoNerves#226 and
PyAutoArray#740; record `complete/2026/12/north-up-import.md`), accepted as a known limitation in its review
round 3.

Today `autonerves.fitsable.hdu_list_for_output_from` (every `output_to_fits`) stamps `PYROWS='NATIVE'` on every
HDU it builds, including raw pixels copied from another tool's file. A later `orientation="wcs"` load of such a file
refuses with a clear error (never a silent mirror), but the card can be wrong.

Make every image and mask writer declare its row order through one typed path, so the card is only written where
the library knows the rows are native: `fits_imaging`, `aplt.fits_array`, `native_for_fits`, the tracer and ellipse
plotters, and adapt-image caches. Keep the generic numeric I/O (uv tables, shape (N, 2)) free of the flip.

Witness: an array loaded from an external north-up FITS with `orientation="native"` and written back out carries no
`PYROWS='NATIVE'` card (or one recording its true order); a library-built array still carries it; a round trip
through each listed writer reloads with data, noise, PSF and mask registered.
