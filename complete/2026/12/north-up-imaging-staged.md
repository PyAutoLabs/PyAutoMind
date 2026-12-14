North-up imaging epic: one convention. Every `.fits` image loads north-up (+y north, +x west) by default since **2026.12.14.1**, the same frame as the interferometer since 2026.12.12.1 (PyAutoArray#735), so imaging and interferometer fits of the same lens report the same signs. This was checked on the released code 2026-12-14: a source 2" east and 1" north gives (y, x) = (+1, -2) from a north-up FITS loaded with the default and from the dirty image of MeasurementSet-convention visibilities, and the forward model matches those visibilities to 6e-17 (mirrored in y: 2.0).

Origin: HRSAstro's report on PyAutoLabs/.github discussion #47 (interferometer images upside down, dirty S/N maps, units). All five of its points shipped: PyAutoArray#735 (2026.12.12.1) and PyAutoArray#724.

Pieces:
- Phase 1, import and typed writers: `complete/2026/12/north-up-import.md`, `north-up-typed-writers.md`.
- Phase 2a/2b, frame in identifiers and aggregator: `north-up-p2a-fit-identifier.md`, `north-up-p2b-dataset-frame.md`. 2c and 2e were cut by the 2026-12-13 ruling.
- A1, dataset stamps: `north-up-a1-dataset-stamps.md`. A2, coordinate files: `north-up-a2-coordinate-conversion.md`.
- B, the default switch: `north-up-b-default-switch.md`, including the sky-frame helpers `ag.convert.model_angle_from_pa` / `pa_from_model_angle` / `east_north_from` / `yx_from_east_north`.
- Research: `plus-y-north-at-fits-load.md` (PyAutoArray#737).

Moved out at close (human, 2026-12-14):
- The workspace WCS orientation guide: `draft/docs/autolens_workspace/wcs_orientation_reader_guide.md`.
- The visualization re-render and its broken release trigger: `draft/maintenance/autolens_visualization/rerender_galleries_north_up_release.md`.
- The euclid conversion: `draft/feature/euclid/euclid_dr1_v2_north_up_conversion.md`.
- The reply to HRSAstro on discussion #47 goes through `/community`.

Leftovers shipped 2026-12-14: the WCS guide (`complete/2026/12/wcs-orientation-guide.md`), the gallery re-render (`complete/2026/12/rerender-galleries-north-up.md`) and its release trigger (`complete/2026/12/release-viz-dispatch.md`), the reduce wording (`complete/2026/12/orientation-wording-north-up.md`); the reply to HRSAstro was posted and the discussion closed as answered. The euclid conversion is still open.

## Original prompt

# North-up imaging: one convention (opt-in import shipped; next audit the data, then switch the default)

Type: feature
Target: autoarray
Repos:
- @PyAutoArray
- @PyAutoNerves
- @PyAutoFit
- @PyAutoGalaxy
- @PyAutoLens
- autolens_workspace
- autogalaxy_workspace
- HowToLens
- HowToGalaxy
- euclid_strong_lens_modeling_pipeline
Themes:
- release
Difficulty: large
Autonomy: supervised
Priority: normal
Status: active
Issued: 2026-12-11
Consequence: judge
Witness: Stage 1 is done when all of these hold. A north-up FITS (CD1_1<0, CD2_2>0) imported with the new orientation step gives +y = north, +x = west, with assertions (known-answer test, not a round trip, asymmetric PSF and mask). A save and reload through every image/mask writer keeps data, noise, PSF, mask, covariance and over-sampling registered. After the switch, FITS loads are north-up by default and `orientation="native"` reproduces the old pixel layout exactly.
Review-minutes: 20
Unattended: needs-slicing
Lane: any
Filed: 2026-12-11

Epic. Comes from the research task PyAutoArray#737 (`active/plus_y_north_at_fits_load.md`), human decision
2026-12-11: **adopt A, staged**. Evidence, including the adversarial Astra review, is in
`Science/scratch/plus_y_north_research_2026-12/` (`decision.md`, `astra_review/REVIEW.md`, `inventory.md`,
`known_answer.py`).

## Human ruling 2026-12-13: one convention, descoped
The library adopts a single convention (north-up) instead of keeping two frames side by side long term. The staged
opt-in machinery already shipped (phase 1, 2a, 2b) stays: it is harmless with one frame, and the `PYROWS` card keeps
identifying library-written files. Results from before the switch are re-run (no migration helper). Cut as only needed
while two frames coexist: 2e (chaining check; design notes kept below), 2c's checkpoint-layout card, the 2b follow-ups
(frame on derived masks, `PYFRAME` in ordinary loads), opt-in examples, the lenstronomy converter, and keying the euclid
tools on a recorded frame. 2d moved out of the epic as a standalone bug
(`draft/bug/autoarray/should_simulate_deletes_unmarked_datasets.md`). Remaining work: **A** dataset audit and
coordinate-file conversion, then **B** the switch.

## Target frame
+y = north, +x = west on the sky. This is the frame of #736 (interferometer), COOLEST, herculens' default grid and
Lenstool, so their parameters map number for number. lenstronomy is mirrored in x (its x is the RA offset, east).
Under this frame the model angle is 90 + PA, so the COOLEST phi equals the PA. Relative to today's imaging frame,
the y centre, ell_comps[0], gamma_2 and multipole_comps[0] change sign; shapelets and light multipoles change in a
way that depends on the angle (see the review, finding 4).

## Stage 1: additive and opt-in (nothing a user already has changes)

### Phase 1: orientation-resolving import and typed writers (PyAutoArray, PyAutoNerves)
SHIPPED 2026-12-12 (PyAutoNerves#226, PyAutoArray#740; record `complete/2026/12/north-up-import.md`), except the
typed writers: re-filed and shipped 2026-12-13 (record `complete/2026/12/north-up-typed-writers.md`). Follow-up fix shipped as PyAutoArray#741.
Typed writers: PyAutoArray#742, PRs PyAutoNerves#227, PyAutoArray#743, PyAutoGalaxy#848, PyAutoLens#923 merged 2026-12-13
(release Nerves -> Array -> Galaxy -> Lens, replacing the `TODO(release)` floors). **Phase 1 is complete.** Follow-up bug found there:
`complete/2026/12/adapt-cache-zoom-miss.md` (PyAutoGalaxy#850 merged 2026-12-13; adapt cache always misses under `fits_are_zoomed`;
unblocked, #848 merged).
- An explicit orientation step on import, e.g. an `orientation=` argument on `Imaging.from_fits` /
  `Array2D.from_fits` / `Mask2D.from_fits`, or an importer. It resolves the orientation from the WCS where present,
  with rotation and parity checks (euclid `scripts/tools/sky_frame.py` is a template), or from a value the user
  declares. Ambiguous cases (rotated WCS, east-positive columns, no WCS and nothing declared) are refused, not
  guessed. The default stays today's behaviour.
- Record the resolved frame per HDU in a card in the FITS header. The card records what happened; it never decides
  orientation on its own (review finding 2).
- Typed image and mask writers that every writer goes through: `fits_imaging`, `aplt.fits_array`, `native_for_fits`,
  the tracer and ellipse plotters, and adapt-image caches (review finding 3).
- State the array order for covariance matrices and over-sampling maps passed to `Imaging.from_fits`, and permute
  them with the data (finding 7).
- `pixel_coordinates_wcs_2d_from` uses the resolved row mapping, not a fixed sign.
- Unit tests: port `known_answer.py` with assertions; reload with an asymmetric mask, PSF and covariance.
- The flip stays out of the generic `autonerves.fitsable` numeric I/O, which also carries uv tables of shape (N, 2).

### Phase 2: frame in results, identifiers and aggregator (PyAutoFit, PyAutoGalaxy, PyAutoLens)
2a SHIPPED 2026-12-13 `complete/2026/12/north-up-p2a-fit-identifier.md` (PyAutoFit#1857).
2b SHIPPED 2026-12-13 `complete/2026/12/north-up-p2b-dataset-frame.md` (PyAutoFit#1858, PyAutoArray#744, PyAutoGalaxy#852,
PyAutoLens#924; pending release). Phase 2 is closed by the 2026-12-13 ruling: 2c and 2e were cut (prompts removed; see git
history of `draft/feature/autogalaxy/north_up_p2{c,e}_*.md`), 2d became a standalone bug.
2e design notes, if ever revived: priors from a result carry a copied `_chain_provenance` stamp (same prior id), result
instances go in a weak identity registry, and one check runs at the start of `_fit_and_output`; floats copied out of
instances stay uncatchable.

### A. Dataset audit and coordinate-file conversion (workspaces, HowTos, euclid fixtures)
Audit done; A1 SHIPPED 2026-12-13 `complete/2026/12/north-up-a1-dataset-stamps.md` (autolens_workspace#746); A2
A2 shipped with B (`complete/2026/12/north-up-a2-coordinate-conversion.md`).
- Audit every shipped real dataset one by one:
  - sdssj1011+0143 is already stored row-reversed (`prep.py:300-310`);
  - check which frame the rxj1131 literature positions (Suyu et al. 2013) are in;
  - the a2744 cluster/weak data use an east-positive frame;
  - the cut-out in `scripts/cluster/lenstool/data.py:437-438` flips columns "so +x points West"; check that against
    the RELICS header;
  - slacs1430, cosmos_web_ring and group 102021990.
- One-off conversion of the shipped coordinate files with the simple y -> -y rule (they hold only centres and positions):
  about 10 JSON files in autolens_workspace (group 102021990, sdssj1011, rxj1131), 5 stored HowToLens outputs, 16 euclid
  test fixtures, and the hard-coded y values in the real-data `start_here` scripts. Lands together with B (the files
  must match the default they are loaded with).

Audit done 2026-12-13: `Science/scratch/north_up_dataset_audit/AUDIT.md`. Rulings (human 2026-12-13, as recommended):
1. cosmos_web_ring (rotated ~20 deg), sdssj1011 (71 deg detector frame) and slacs1430 (rotated 90 deg) are shipped as stored
   and stamped `PYROWS='NATIVE'` (load exactly as today, frame "unknown", documented as not north-up); slacs1430's plotting
   guide gets the right pixel scale (0.05).
2. a2744 keeps its east-positive frame (never goes through `from_fits`), documented.
3. B's default is `orientation="wcs"`: library-written (`PYROWS`) files load as stored; a WCS-less mask loaded with its
   data follows the data's resolved frame; users' own WCS-less card-less files are refused with a pointer to "native".
4. HowToLens stored outputs are re-run after B (every north-up fit's identifier changes).
Audit also found current bugs fixed in A: group/rxj1131 coordinate files are already north-up (mirrored against today's
load; they need no conversion), smacs0723 cut-out column flip (`scripts/cluster/lenstool/data.py:439`) is wrong, and the
euclid simulator writes memory order under a north-up WCS.

### B. Switch the default to north-up (PyAutoArray, PyAutoNerves, PyAutoGalaxy, PyAutoLens, euclid, workspaces, docs)
COMPLETE 2026-12-14, released in 2026.12.14.1 (record `complete/2026/12/north-up-b-default-switch.md`, PyAutoArray#745). The euclid pipeline stays on the native pin for DR1 v1; its conversion is `draft/feature/euclid/euclid_dr1_v2_north_up_conversion.md`.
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

## Supersedes
The "KEEP the current conventions" bullet in phase 3 of `active/sky_orientation_euclid_dr1_and_library.md`.

## Linked epics
- `data-reduction` phase 1b is the producer side of this epic's FITS contract: PyAutoReduce writes the north-up FITS
  that the `orientation="wcs"` import consumes; its frame products are in the detector frame and need an agreed
  declaration. Prompt: `complete/2026/12/data-reduction-p1b-fits-contract.md`. The contract is written in
  PyAutoReduce `docs/design/fits_contract.md` (PyAutoReduce#103, PR #105; workspace guide
  autoreduce_workspace#13), which cites this epic. PYROWS: PyAutoReduce never writes it (it marks
  PyAutoArray's own rows-in-memory-order files and would block the `orientation="wcs"` import);
  decided 2026-12-12. Frame products declare their frame via header WCS plus the joint-inversion 1c
  manifest Jacobian/roll. Known deviations, flagged on #103 and not fixed: NIRC2 mosaics carry a
  north-up WCS over detector-frame pixels (`orientation="wcs"` would wrongly accept them); SDSS
  survey cutouts keep a rotated WCS (refused, correctly).
