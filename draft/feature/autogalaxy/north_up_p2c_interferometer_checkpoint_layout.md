# North-up phase 2c: declare the interferometer checkpoint layout; orient the external primary beam (Galaxy, Array)

Type: feature
Target: autogalaxy
Repos:
- PyAutoGalaxy
- PyAutoArray
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: draft
Consequence: judge
Lane: any
Epic: active/north_up_imaging_staged.md (stage 1, phase 2, piece 2c of 2a-2d; review finding 8)
Filed: 2026-12-13
Witness: a checkpoint written and reloaded with an asymmetric mask and primary beam keeps them registered; table HDUs carry no PYROWS card; a legacy checkpoint without the layout card still loads; `Interferometer.from_fits` with a north-up real-space mask refuses (or orients) a raw primary beam instead of misregistering it.

Independent of 2a and 2b. Survey 2026-12-13:
- Written by `autogalaxy/interferometer/model/analysis.py:141-271` (`interferometer_hdu_list_from`) with no `rows_native`, so every HDU (uv and scalar tables included) gets `PYROWS=NATIVE`. Read by `aggregator/interferometer/interferometer.py:39-75` (by EXTNAME with legacy positional fallback), :78-178 (sparse terms, `MASKFP` fingerprint), :235-267; only the mask goes through `mask_header_from`.
- Add a module-level declaration (e.g. `INTERFEROMETER_CHECKPOINT_LAYOUT`): `native_2d` = mask, primary_beam, dirty_image, dirty_beam, fine grids; `operator` = nufft_precision_operator; `table` = data, noise_map, uv_wavelengths, sparse_terms_scalars. Primary layout card (e.g. `PYLAYOUT='IFCKPT1'`); `rows_native` per HDU from the declaration (tables get no card). Reader never applies sky orientation to a checkpoint, asserts `PYROWS=NATIVE` on `native_2d` HDUs when the layout card is present; no card = legacy = native. Fingerprint stays in mask-native order.
- External beam: `Interferometer.from_fits(primary_beam_path=)` (`autoarray/dataset/interferometer/dataset.py:380-392`) reads raw via `ndarray_via_fits_from`. Add `orientation=` to the beam load, or refuse when the real-space mask frame is not "unknown".
