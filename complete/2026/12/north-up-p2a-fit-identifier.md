North-up stage 1, phase 2, piece 2a (PyAutoFit): opt-in `Analysis.identifier_tag()` (default None). A set tag enters the fit identifier through an unambiguous encoding, is recorded (`files/analysis_tag.json` / database), and is checked against the output folder and its zip before `restore()` and again after, so a resume or reload under another tag raises `AnalysisTagMismatch` before anything is written. Untagged identifiers are byte-for-byte unchanged (pinned to main). Forwarded by `with_model` and analysis factors; factor graphs must agree positionally; grid-search parents check and record the tag and scrape by the tagged id; database checks create no rows.

Shipped: PyAutoFit#1857 (issue #1856). Tests: 39 in `test_analysis_tag.py`, each failing without its fix; `test_autofit` 4567, `test_autogalaxy` 2858, `test_autolens` 1344. Astra code review: 1 blocker + 6 majors, all fixed before merge. Rulings (human 2026-12-13): bare `af.Model.from_json` across tags unchecked (phase 3 helper is the route); no identifier-version bump. Behaviour note: every fit opens its own output zip read-only before restore to read the tag record.

Next: 2b (`draft/feature/autogalaxy/north_up_p2b_dataset_frame_and_aggregator.md`) supplies the tag from the dataset sky frame; 2c independent; 2d needs the marker-migration ruling.

- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1857

## Original prompt

# North-up phase 2a: an opt-in analysis tag in the fit identifier, recorded and checked on resume (PyAutoFit)

Type: feature
Target: autofit
Repos:
- PyAutoFit
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: draft
Consequence: judge
Lane: any
Issued: 2026-12-13
Issue: https://github.com/PyAutoLabs/PyAutoFit/issues/1856
Epic: active/north_up_imaging_staged.md (stage 1, phase 2, piece 2a of 2a-2d)
Filed: 2026-12-13
Witness: an Analysis whose `identifier_tag()` returns None produces exactly today's identifier (an existing output folder resumes unchanged); a tag changes the identifier; resuming an output folder whose recorded tag differs from the analysis tag raises before any metadata is rewritten.

Piece 2a of north-up phase 2 ("frame in results, identifiers and aggregator"). Generic PyAutoFit plumbing; it never says "sky", only an opaque tag. Human approved 2026-12-13 with rulings: (1) a bare `af.Model.from_json` across frames stays unchecked here, phase 3's migration helper is the supported route (document it); (2) no `identifier_version` bump, because only opted-in fits change hash.

Survey (2026-12-13, file:line on main):
- Identifier: `autofit/non_linear/paths/abstract.py:300-316` hashes `[search, model] + [unique_tag]`; fields at :287-289; set in `abstract_search.py:310-315`. Add `Analysis.identifier_tag() -> Optional[str]` (default None) and an `analysis_tag` IdentifierField appended only when not None, like `unique_tag`. Propagate through `DatabasePaths` (`paths/database.py:40,256`), `create_child` / `copy_with_paths`, grid-search and sensitivity child paths.
- Combined and factor-graph analyses: all tags must agree, else raise.
- Record: write `files/<tag file>.json` (e.g. `analysis_tag.json`) from `save_all` (`paths/directory.py:382-402`).
- Check: in `_fit_and_output` right after `paths.restore()` (`abstract_search.py:315`) and before `pre_fit_output` (:374-381, which rewrites metadata on every incomplete resume): if the recorded file exists and differs from the analysis tag, raise; missing file = no tag. Covers `start_resume_fit` (:396) and `result_via_completed_fit` (:515-566). Custom `identifier=` and `is_identifier_in_paths=False` bypass the hash, so this check is what protects them; test both.
- Echo the tag into `dataset_identity.json` (`status/identity.py`) for the results index only (best-effort, never enforces).
- Fix the `Analysis.dataset_identity` docstring that claims Array/Lens fill it in (no override exists).
Follow-on: 2b (Array/Galaxy/Lens supply the tag from the dataset frame) needs this merged.
