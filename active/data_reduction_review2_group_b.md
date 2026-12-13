# Data reduction: second Astra review, group B (findings 5, 12, 13)

Type: feature
Target: PyAutoReduce
Repos:
- PyAutoReduce
Themes:
- reduce
- psf
- maturity
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: a mixed SM3/SM4 ACS stack and an ACS exposure without EXPSTART are refused before any download with an actionable error; the ACS F814W mosaic note and decision page no longer claim there is no library-PSF route (statuses, dates, evidence unchanged); a passed bar with an absolute or non-scripts/ script path or a non-40-hex revision is rejected; workspace maturity_surfaces --check still passes.
Lane: wsl-data
Epic: data-reduction
Filed: 2026-12-13
Issued: 2026-12-13
Issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/121

Group B of the second Astra review (`Science/scratch/data_reduction_astra_review_2/astra_review.md`,
triage `TRIAGE.md`). The fixes for its blockers and group A shipped as PyAutoReduce#120.

## Rulings (human, 2026-12-13)

"5. refuse for now, 12. refresh it, 13. path revision checks only"

## Plan (approved 2026-12-13)

- **5, refuse mixed epochs:** decide SM3/SM4 per ACS exposure (`autoreduce/psf/stdpsf.py:109-115, 550`),
  require EXPSTART on every exposure; a stack spanning both epochs stops before any download or
  drizzle, pointing at splitting by epoch or `psf_backend="epsf"`. Tests: mixed refused, missing date
  refused, single epoch unchanged.
- **12, refresh the note:** `autoreduce/maturity.yaml:38` and `docs/maturity/hst_acs_F814W_mosaic.md:18`
  state the STScI library PSF is now the HST default and beats route A on held-out stars, and the 1430
  central misfit is still open. Statuses, ruled dates and evidence unchanged; check other notes for
  statements 6a made false.
- **13, format checks only:** `reproduction.script` a relative path under `scripts/` ending `.py`, no
  `..`; `reproduction.pyautoreduce_revision` a full 40-hex SHA; `result` any non-empty text; no
  repository lookups. Update `docs/maturity/README.md`. Tests for each rejection and a valid block.
