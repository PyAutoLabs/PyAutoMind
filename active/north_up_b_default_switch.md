# North-up B: switch the default FITS load to north-up (orientation="wcs")

Type: feature
Target: autoarray
Repos:
- PyAutoNerves
- PyAutoArray
- PyAutoGalaxy
- PyAutoLens
- autolens_workspace
- autogalaxy_workspace
- HowToLens
- euclid_strong_lens_modeling_pipeline
Difficulty: large
Autonomy: supervised
Priority: normal
Status: draft
Consequence: judge
Lane: any
Epic: active/north_up_imaging_staged.md (piece B; human ruling 2026-12-13: one convention)
Filed: 2026-12-13
Issued: 2026-12-13
Issue: https://github.com/PyAutoLabs/PyAutoArray/issues/745
Witness: with no orientation argument, a standard north-up FITS (CD1_1<0, CD2_2>0) loads +y north, +x west; a library-written file (`PYROWS='NATIVE'`) loads as stored; a user's WCS-less, card-less file is refused with a pointer to `orientation="native"`; `orientation="native"` and the native config option reproduce today's arrays byte for byte; the shipped workspace datasets and coordinate files agree under the default (A2 lands in the same release).

Same release as A2 (`draft/feature/autolens_workspace/north_up_a2_coordinate_conversion.md`). Epic section B, verbatim:

### B. Switch the default to north-up (PyAutoArray, PyAutoNerves, PyAutoGalaxy, PyAutoLens, euclid, workspaces, docs)
Gate: A is done.
- FITS image loads resolve to north-up by default; `orientation="native"` stays as the escape hatch and reproduces the old
  layout exactly. Decided (human 2026-12-13): a config option (Nerves layered config, one line in the user's config)
  makes `"native"` the default load again with no script edits; it ships **off**, so the default is north-up.
- The `"wcs"` default must load `PYROWS='NATIVE'` files as stored. Today an explicit `"wcs"` or `"north_up"` on them raises;
  A1 stamped cosmos_web_ring, sdssj1011 and slacs1430 relying on this. smacs0723 `data.fits` is gitignored: local copies
  stay wrong until deleted (the writer only runs when the file is missing); say so in the release note.
- Decide card-less files without a WCS (simulated datasets written by older versions): flip by FITS convention or
  refuse with a pointer to `orientation="native"`.
- Interferometer: checkpoint reads stay as they are; the external primary-beam load follows the default.
- Euclid: the raw `fits.getdata` peak reads (`util.py:1456-1493, 1634-1663`) use the resolved frame (finding 6);
  `sky_frame.py` and `wcs_dict_from` assume north-up. DR1 products stay frozen; the catalogue says DR1 models are mirrored
  in y relative to post-switch fits unless DR1 is re-run.
- Sky-frame helpers: PA east of north <-> model angle (model angle = 90 + PA) and east/north offsets.
- The WCS reader guide describes the one frame.
- One release with a version note ("re-run fits from earlier versions; use `orientation=\"native\"` for old datasets"),
  plus the usual Eyes re-render.

Approved plan 2026-12-13 (on the issue). Rulings: config `fits: default_orientation: wcs` in PyAutoArray `general.yaml`; keyword `data=`; explicit "wcs" equals the default; PYROWS beats WCS; euclid native pin first; HowToLens re-runs dropped (witness); merge gate: NIRC2 mosaic bug lands before the PyAutoArray PR merges.
