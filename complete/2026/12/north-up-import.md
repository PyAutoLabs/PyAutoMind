North-up imaging, stage 1 phase 1: opt-in orientation-resolving FITS import. Merged 2026-12-12 as PyAutoNerves#226 (9eb9441c) then PyAutoArray#740 (79541e4c) via human /prm; issue PyAutoArray#738 closed.

What shipped:
- `orientation="native" | "north_up" | "wcs"` on `Array2D.from_fits`, `Mask2D.from_fits`, `Convolver.from_fits` and `Imaging.from_fits`; default `"native"` is byte-identical to before. `"wcs"` resolves from the header through astropy and refuses rotated, east-positive, non-RA/DEC, pole-crossing or missing WCS.
- `PYROWS='NATIVE'` card (PyAutoNerves `stamp_native_rows` / `rows_are_native_from`) stamped by `hdu_list_for_output_from`; files carrying it are never flipped and asking to flip one raises `OrientationException`. Opt-in loads refuse when the installed autonerves cannot write the card.
- `Imaging.from_fits` keeps data, noise, PSF and covariance registered under a flip: covariance permuted; a noise map with its own WCS must map each pixel to the data's sky position (`check_companion_registered`, 9x9 samples); array-valued over-sampling maps refused when rows flip; `Grid2D.from_fits` unchanged (no `orientation`).
- `Header.rows_flipped` / `sky_frame`; `pixel_coordinates_wcs_2d_from(rows_flipped=)`.

Gates: five Astra review rounds (3-5 on gpt-6.3 medium), round 5 CLEAN; 52 orientation tests, each round's new tests control-failed on the previous code; Nerves 390 and PyAutoArray 2805 passed; smoke 7/7; scoped Heart GREEN; PR CI green.

Not shipped from phase 1: typed writers (the card is stamped on any array `output_to_fits` writes, including external pixels; a later `"wcs"` load refuses rather than mirrors), re-filed as `draft/feature/autoarray/north_up_typed_writers.md`. Follow-up: small-datasets covariance crop on default loads, PyAutoArray#739 / PR #741. Human decision 2026-12-12: release after these merges without waiting for stage 1 phases 2-5. NEXT in the epic (`active/north_up_imaging_staged.md`): phase 2, frame in results, identifiers and aggregator.

- pending-release: PyAutoNerves@https://github.com/PyAutoLabs/PyAutoNerves/pull/226
- pending-release: PyAutoArray@https://github.com/PyAutoLabs/PyAutoArray/pull/740

## Original prompt

# North-up imaging, stage 1 phase 1: opt-in orientation-resolving FITS import (PyAutoArray, PyAutoNerves)

Type: feature
Target: autoarray
Repos:
- @PyAutoArray
- @PyAutoNerves
Themes:
- release
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: active
Issued: 2026-12-11
Issue: https://github.com/PyAutoLabs/PyAutoArray/issues/738
Consequence: judge
Epic: active/north_up_imaging_staged.md (stage 1, phase 1)
Filed: 2026-12-12

Phase 1 of the north-up imaging epic (`active/north_up_imaging_staged.md`), split out at close-out on
2026-12-12 so the epic prompt stays active for phases 2-5. The task ran from the epic prompt; this file holds
its phase-1 scope as filed:

- An explicit orientation step on import, e.g. an `orientation=` argument on `Imaging.from_fits` /
  `Array2D.from_fits` / `Mask2D.from_fits`, or an importer. It resolves the orientation from the WCS where present,
  with rotation and parity checks, or from a value the user declares. Ambiguous cases (rotated WCS, east-positive
  columns, no WCS and nothing declared) are refused, not guessed. The default stays today's behaviour.
- Record the resolved frame per HDU in a card in the FITS header. The card records what happened; it never decides
  orientation on its own.
- Typed image and mask writers that every writer goes through: `fits_imaging`, `aplt.fits_array`, `native_for_fits`,
  the tracer and ellipse plotters, and adapt-image caches. (NOT shipped in phase 1: re-filed as
  `draft/feature/autoarray/north_up_typed_writers.md`.)
- State the array order for covariance matrices and over-sampling maps passed to `Imaging.from_fits`, and permute
  them with the data.
- `pixel_coordinates_wcs_2d_from` uses the resolved row mapping, not a fixed sign.
- Unit tests: port `known_answer.py` with assertions; reload with an asymmetric mask, PSF and covariance.
- The flip stays out of the generic `autonerves.fitsable` numeric I/O, which also carries uv tables of shape (N, 2).
