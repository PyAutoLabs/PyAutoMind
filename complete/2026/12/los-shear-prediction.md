## los-shear-prediction
- issue: https://github.com/PyAutoLabs/PyAutoLens/issues/930
- completed: 2026-12-17
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/931
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/931
- summary: |
    Merged on the human's command in chat; CI was green. Slice 2 of the line-of-sight shear model: `al.LineOfSightPrediction` predicts the shear and convergence of each sight line from a list of perturbers, to first order, and builds the matching full or minimal field. `tracer_from` refuses a perturber which is also in the galaxies.
    The code is `autolens/lens/line_of_sight/prediction.py`, with the distance ratios `shear_ratio_od_from` and `shear_ratio_ds_from`.
    Evidence: the shears, convergences and gamma_LOS match full multi-plane ray tracing; the error falls by 4 (within 10%) per halving of the perturber masses. Full suite before the PR: 1475 passed, 1 xfailed.
    Limits for slice 3: convergence is reported but not given to the fields, so traced positions differ from multi-plane ray tracing at first order in it; flexion is not included; the duplicate check is untested for separate copies of profiles which hold arrays.
    Trap: test the second-order scaling at small masses (1/8 and below here), as third-order terms change the ratio at larger ones.
    Next: slice 3, `draft/feature/autolens/effective_los_shear_s3_matched_mocks_and_migration.md`.

## Original prompt

# Predict line-of-sight shears from perturbers

Type: feature
Target: PyAutoLens
Repos:
- PyAutoLens
Autonomy: supervised
Priority: high
Status: draft
Consequence: judge
Epic: effective-los-shear
Phase: 2
Witness: the predicted plane terms and gamma_LOS of weak, distant perturbers match full multi-plane ray tracing, with an error that falls as the square of the shear, and a perturber already in the tracer is refused.
Lane: local-dev
Filed: 2026-12-16
Issue: https://github.com/PyAutoLabs/PyAutoLens/issues/930
Issued: 2026-12-17

Predict the plane terms and gamma_LOS from a list of perturbers, with a guard against counting one twice. Save the true plane terms, the prediction, the frame and the approximation order.

Ray tracing through the fields moved into slice 1 on 2026-12-16. The matrices are in `autolens/lens/line_of_sight/`. The distance-ratio helpers (`shear_ratio_od_from`, `shear_ratio_ds_from`) were cut from slice 1 as unused, so this slice adds them; tested versions are in the closed PyAutoGalaxy#859.

## Seam

Slice 2 of 3 of `draft/feature/autolens/effective_los_shear.md` (epic `effective-los-shear`): owns PyAutoLens; after slice 1 (PyAutoLens#927) has merged; before slice 3.
