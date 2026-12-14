North-up B (PyAutoArray#745): `.fits` image loads are north-up by default (`orientation="wcs"`); `orientation="native"` and the config option `fits: default_orientation: native` restore the old layout; files with `PYROWS='NATIVE'` load as stored; files with neither a WCS nor the card are refused. Released in **2026.12.14.1** (PyAutoHands run 49324368641); the Array and Lens release pages carry an Upgrading note.

Human rulings: fit identifiers do not depend on the sky frame (`SKY_FRAME_IN_IDENTIFIER = False`, tagging code kept); the PyAutoFit resume likelihood check covers frame changes.

Merged:
- Libraries: PyAutoLabs/PyAutoNerves#228, PyAutoLabs/PyAutoArray#746, PyAutoLabs/PyAutoGalaxy#853, PyAutoLabs/PyAutoLens#926, PyAutoLabs/PyAutoCTI#135 (CTI loaders pinned native).
- Gate: PyAutoLabs/PyAutoReduce#124 (NIRC2 mosaics write an honest rotated WCS; separate record).
- Downstream: PyAutoLabs/euclid_strong_lens_modeling_pipeline#150 (native pin, config/ and hpc/config), PyAutoLabs/autolens_workspace_test#390 (cluster fixture stamped).
- A2: PyAutoLabs/autolens_workspace#747 (group 102021990 scaling_galaxies.csv y flipped), PyAutoLabs/euclid_strong_lens_modeling_pipeline#151 (simulator stamps PYROWS, simulated dataset re-stamped).
- Release fixes caught by integration: PyAutoLabs/PyAutoGalaxy#854 (database combined-fit adapt images used child.model = None, regression from #852), PyAutoLabs/PyAutoHeart#401 (Colab check ran candidates on the released workspace tag).

Not done here, moved on: the euclid pipeline stays on the native pin for DR1 v1 (frozen); its north-up conversion is `draft/feature/euclid/euclid_dr1_v2_north_up_conversion.md` (human ruling 2026-12-14: v2 gives up v1 compatibility).

## Original prompt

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
