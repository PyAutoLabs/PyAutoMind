# Linear map and write-up

Type: research
Target: autoreduce_workspace
Autonomy: supervised
Priority: normal
Status: draft
Consequence: judge
Blocked-by: PyAutoArray#750 (`DatasetModel.grid_linear_map` / `from_wcs` must merge first)
Epic: model-stars-in-real-reduced-data-with
Phase: 4
Witness: positions across exposures agree under `from_wcs` to the plan's tolerance, and the README records every comparison.
Lane: local-dev
Filed: 2026-12-18

(after PyAutoArray#750 merges): repeat slice 3 with `DatasetModel.from_wcs`, checking it against PyAutoArray's `orientation.py` Jacobian helpers and the PyAutoReduce frames manifest; write the README of what agreed.

## Seam

Slice 4 of 4 of `draft/research/autoreduce_workspace/model_stars_in_real_reduced_data_with.md` (epic `model-stars-in-real-reduced-data-with`): owns (no repo named); after slice 3 (Exposure stars with `DatasetModel`); last. One unattended run; reviewed against its own witness; revertible on its own PR(s).
