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
