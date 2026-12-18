# Mosaic stars

Type: research
Target: autoreduce_workspace
Autonomy: supervised
Priority: normal
Status: draft
Consequence: judge
Epic: model-stars-in-real-reduced-data-with
Phase: 2
Witness: flux, position and chi2_nu agree per star to the plan's tolerance, or the README names each mismatch and the side at fault.
Lane: local-dev
Filed: 2026-12-18

: fit every validation star of one reduction's mosaic (J1430 F160W) with the shipped `psf_full`, PyAutoFit + PyAutoArray, and compare with `fit_star` run on the same stamps.

## Seam

Slice 2 of 4 of `draft/research/autoreduce_workspace/model_stars_in_real_reduced_data_with.md` (epic `model-stars-in-real-reduced-data-with`): owns (no repo named); after slice 1 (Birth `autoreduce_workspace_test`); before slice 3 (Exposure stars with `DatasetModel`). One unattended run; reviewed against its own witness; revertible on its own PR(s).
