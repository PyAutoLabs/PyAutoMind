# North-up imaging, staged: opt-in orientation-resolving import first, default switch later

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
Witness: Stage 1 is done when all of these hold. A north-up FITS (CD1_1<0, CD2_2>0) imported with the new orientation step gives +y = north, +x = west, with assertions (known-answer test, not a round trip, asymmetric PSF and mask). A save and reload through every image/mask writer keeps data, noise, PSF, mask, covariance and over-sampling registered. Resuming or chaining across frames raises an error. Existing user files and scripts behave exactly as before unless the user opts in.
Review-minutes: 20
Unattended: needs-slicing
Lane: any
Filed: 2026-12-11

Epic. Comes from the research task PyAutoArray#737 (`active/plus_y_north_at_fits_load.md`), human decision
2026-12-11: **adopt A, staged**. Evidence, including the adversarial Astra review, is in
`Science/scratch/plus_y_north_research_2026-12/` (`decision.md`, `astra_review/REVIEW.md`, `inventory.md`,
`known_answer.py`).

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
Split 2026-12-13 into four prompts (human approved; no workspace edits in 2a-2c):
2a SHIPPED 2026-12-13 `complete/2026/12/north-up-p2a-fit-identifier.md` (PyAutoFit#1857) ->
2b SHIPPED 2026-12-13 `complete/2026/12/north-up-p2b-dataset-frame.md` (PyAutoFit#1858, PyAutoArray#744, PyAutoGalaxy#852, PyAutoLens#924; pending release);
2c `draft/feature/autogalaxy/north_up_p2c_interferometer_checkpoint_layout.md` (Galaxy/Array, independent);
2d `draft/feature/autoarray/north_up_p2d_should_simulate_positive_marker.md` (Array; marker-migration ruling open);
2e `draft/feature/autogalaxy/north_up_p2e_chaining_frame_check.md` (chaining without adapt images; deferred from 2b ruling R2).
2b rulings: joint graphs mixing tagged/untagged refused in stage 1; `PYFRAME` honoured only by the aggregator for now.
Rulings: bare `af.Model.from_json` across frames unchecked (phase 3 helper is the route); no identifier_version bump.
- Add the frame to the result metadata and the fit identifier, so a resume, a SLaM chain or a `model.json` prior
  across frames raises an error (finding 9).
- Aggregator reads honour the recorded frame.
- Define the layout of the 2D extensions in interferometer checkpoints (mask, primary beam, dirty image, sparse
  terms, fingerprint) separately from external sky images (finding 8).
- `should_simulate` regenerates only datasets positively identified as reproducible simulations. It never deletes on
  the mere absence of a card.

### Phase 3: sky-frame utilities only (PyAutoGalaxy, PyAutoLens)
Human ruling 2026-12-13: results are started fresh after the switch, so there is **no general migration helper** (no
conversion of instances, `model.json`, priors or samples between frames, and no per-family reflected-grid test matrix;
the 2026-12 research on shapelet and light-multipole angle branches stays in `Science/scratch/plus_y_north_research_2026-12/`
if a converter is ever wanted). What remains:
- Sky-frame utilities: PA east of north <-> model angle (model angle = 90 + PA under north-up), east/north offsets, and a
  lenstronomy x-mirror conversion. This takes over the additive part of phase 3 of the sky-orientation epic.

### Phase 4: workspaces, HowTos, docs
- Opt-in examples.
- The WCS reader guide (phase 4 of the sky-orientation epic) describes both frames and the import step.
- One-off conversion of the shipped coordinate files with the simple y -> -y rule (they hold only centres and positions):
  about 10 JSON files in autolens_workspace (group 102021990, sdssj1011, rxj1131), 5 stored HowToLens outputs, 16 euclid
  test fixtures, and the hard-coded y values in the real-data `start_here` scripts.
- Audit every shipped real dataset one by one:
  - sdssj1011+0143 is already stored row-reversed (`prep.py:300-310`);
  - check which frame the rxj1131 literature positions (Suyu et al. 2013) are in;
  - the a2744 cluster/weak data use an east-positive frame;
  - the cut-out in `scripts/cluster/lenstool/data.py:437-438` flips columns "so +x points West"; check that against
    the RELICS header;
  - slacs1430, cosmos_web_ring and group 102021990.

### Phase 5: euclid pipeline
- The raw `fits.getdata` paths for the lens and source peaks (`util.py:1456-1493, 1634-1663`) use the resolved frame
  (finding 6).
- `sky_frame.py` and `wcs_dict_from` key on the recorded frame.
- DR1 products stay frozen.

## Stage 2: switch the default to north-up
Gate: stage 1 is shipped and the phase-4 dataset audit and coordinate-file conversion are done (no migration-test gate:
human ruling 2026-12-13, results before the switch are re-run, and the release note says so). Euclid DR1 models stay in
the old frame unless DR1 is re-run; the catalogue must say they are mirrored in y relative to post-switch fits.
One release with a version note, migration instructions and an Eyes re-render of real-data figures.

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
