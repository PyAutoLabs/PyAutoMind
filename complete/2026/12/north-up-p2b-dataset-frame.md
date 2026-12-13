North-up imaging stage 1, phase 2, piece 2b (PyAutoLabs/PyAutoGalaxy#851). The dataset's sky frame feeds PyAutoFit's opt-in analysis tag (2a): imaging and ellipse fits on north-up-loaded data get `sky_frame=north_up`, distinct identifiers, and a resume with native-loaded data raises `AnalysisTagMismatch`. Masks and datasets carry `sky_frame`; adapt images must match the dataset frame; `dataset.fits`, `adapt_images.fits` and the adapt cache carry `PYFRAME`; the aggregator restores frames and checks rebuilt datasets and adapt images (per child) against the recorded tag. PyAutoFit also refuses a tagged resume of an untagged folder holding a fit, persists custom `identifier=` strings literally (`.custom_identifier`) and refuses a scrape that would reuse another fit's database row.

Default-loaded data is unchanged: frame "unknown", no tag, identifiers pinned from main (Galaxy `8426725b660c7698a25720dd0bab64d6`, Lens `379bbc458ed97d4a33ec47e5e92f4faa`), default mask dicts and resizes as on main.

Rulings (human, 2026-12-13): joint graphs mixing tagged and untagged analyses refused in stage 1; chaining via `result.instance` without adapt images deferred to 2e (`draft/feature/autogalaxy/north_up_p2e_chaining_frame_check.md`); `PYFRAME` honoured only by the aggregator.

Review: two Astra rounds (9 + 7 findings), all fixed; left by design — the scraper does not check generated child rows against an existing custom row (main re-creates child rows on rescrape), and a database-store north-up retry leaves a stale directory `dataset.fits` (that store reads its own row). Known gap: about 47 derived-mask constructions (blurring, padded convolver) still drop the frame; nothing reads it from them yet.

Tests: Fit 4591, Array 2859, Galaxy 2898, Lens 1351 passed.

- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1858
- pending-release: PyAutoArray@https://github.com/PyAutoLabs/PyAutoArray/pull/744
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/852
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/924

## Original prompt

# North-up phase 2b: dataset sky frame feeds the fit identifier; aggregator restores the recorded frame (Array, Galaxy, Lens)

Type: feature
Target: autogalaxy
Repos:
- PyAutoArray
- PyAutoGalaxy
- PyAutoLens
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: draft
Consequence: judge
Lane: any
Epic: active/north_up_imaging_staged.md (stage 1, phase 2, piece 2b of 2a-2d)
Filed: 2026-12-13
Issued: 2026-12-13
Issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/851
Witness: an imaging fit on a north-up-loaded dataset gets a distinct identifier and records its frame; resuming it with the same data loaded `orientation="native"` raises; a fit on default-loaded data keeps today's identifier; an aggregator-rebuilt dataset carries the recorded frame and refits to the same identifier.

Needs 2a (`Analysis.identifier_tag`, recorded tag and resume check) merged. Survey 2026-12-13:
- PyAutoArray: `AbstractDataset.sky_frame` property; keep the frame on `Mask2D` (today only `rows_native`, `mask_2d.py:752-778`), surviving dict/pytree round trips like `rows_native`. Imaging frame survives masking via `Header.row_provenance_only_from` (`imaging/dataset.py:582,704`).
- PyAutoGalaxy: `AnalysisDataset.identifier_tag()` returns `f"sky_frame={frame}"` only when the frame is not "unknown"; `modify_before_fit` (`analysis/analysis/dataset.py:105`) checks adapt-image frames equal the dataset frame; Lens duplicate `save_attributes` (`autolens/imaging/model/analysis.py:255`) kept in step.
- Aggregator (`autogalaxy/aggregator/imaging/imaging.py:70-110`, `agg_util.mask_header_from` :88-126, `header_for_hdu_from`; Lens `aggregator/fit_imaging.py:26,72`): rebuilt `sky_frame` is always "unknown" today. Write a per-HDU frame card (e.g. `PYFRAME`, only when not unknown; 8-char keyword) and restore it on rebuild; refuse an HDU whose `PYROWS` is not NATIVE while a frame is recorded. Per-HDU because `autofit aggregate_fits.py:104-144` copies extension headers under an empty primary.
- Interferometer frame stays "unknown" until a north-up real-space-mask/beam import exists (see 2c).

From 2a (PyAutoFit#1857), open for 2b: an output with no `analysis_tag` record (untagged or pre-2a) resumed by a tagged analysis is not refused; `pre_fit_output` then writes the record, so the folder holds a mixed fit labelled tagged. Only reachable with a custom `identifier=` or `is_identifier_in_paths=False`. Decide whether 2b warns or refuses when such a folder already holds samples.
Pre-existing (not 2a): a fit with a custom `identifier=` string fails in `save_all` (`'str' object has no attribute 'description'`, `save_identifier` expects an `Identifier`).

Approved plan 2026-12-13 (on the issue). Rulings: R1 joint graphs mixing tagged and untagged analyses refused in stage 1; R2 chaining without adapt images deferred to 2e (`draft/feature/autogalaxy/north_up_p2e_chaining_frame_check.md`); R3 `PYFRAME` honoured only by the aggregator for now.
