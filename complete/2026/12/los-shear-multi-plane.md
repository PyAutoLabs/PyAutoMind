## los-shear-multi-plane
- issue: https://github.com/PyAutoLabs/PyAutoLens/issues/932
- completed: 2026-12-17
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/934
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/875
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/934
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/875
- summary: |
    Merged on the human's command in chat; CI was green. `LineOfSightPrediction.multi_plane_from` gives the exact convergence, shear, reduced shear and rotation of each sight line from a list of perturbers, with the multi-plane recursion of the light path and its Jacobians. The first-order results are unchanged.
    Changed from the prompt: the bent path alone corrects the prediction for point masses but not for halos, where the lensing of one perturber by another is missing (error 2e-3 for a shear of 0.03 and a convergence of 0.11). The recursion includes both.
    Evidence: agrees with finite differences of a multi-plane `Tracer` to 1e-9, and its `los` `reduced_shear` agrees with the image fits of autolens_workspace_test#395 to 1e-5. Full suite with PyAutoLens#935 merged in: 1509 passed, 1 xfailed.
    The `MassSheetFrame` docs (PyAutoGalaxy#875) now give the extra term in the shear when there is a foreground shear.
    Limits: redshifts must be numbers under JAX; the cost grows as the square of the number of different redshifts (40 took 0.6 s); perturber centres are true positions, not observed ones.
    Fact: the exact A_LOS has no rotation, because the deflections of every plane are gradients. The omega_los of `minimal_field_from` is not zero, because `LineOfSightField` leaves out the rotations of its sight lines.

## Original prompt

# Predict line-of-sight shears along the bent light path, and document what a fit measures

Type: feature
Target: PyAutoLens
Repos:
- PyAutoLens
- PyAutoGalaxy
Difficulty: medium
Autonomy: supervised
Priority: medium
Status: draft
Consequence: judge
Epic: effective-los-shear
Witness: for the multi-plane mocks of `scripts/imaging/line_of_sight_shear.py` in autolens_workspace_test, the prediction along the bent path agrees with the exact line-of-sight shear better than the first-order prediction does, by a factor recorded in the PR; predictions on the straight path are unchanged.
Lane: local-dev
Filed: 2026-12-17
Issue: https://github.com/PyAutoLabs/PyAutoLens/issues/932
Issued: 2026-12-17

Follow-up to the three slices of `complete/2026/12/effective-los-shear-parent.md`, named in the plan of autolens_workspace_test#394 which the human approved on 2026-12-17.

## Evidence

A fit to an image measures the reduced shear gamma / (1 - kappa) of A_od^T inv(A_ds) A_os, with the matrices taken along the bent light path. It agrees with that exact value to 4e-5. `LineOfSightPrediction` evaluates every perturber at one `position`, on the straight path. Its error is of second order but can exceed the fit errors: about 0.002 for a shear of 0.029, against errors of 0.0002 to 0.0003. It does not shrink when the perturbers are further away, so it is not flexion.

## Work

0. **Corrected on 2026-12-17 (plan approved by the human).** Prototypes show that the bent path alone corrects the prediction for point masses (error 4e-4 to 1e-5) but not for halos (2e-3 before and after), where the lensing of one perturber by another is missing. The standard multi-plane recursion of the positions and Jacobians agrees with full ray tracing to 1e-11 for both. The plan adds it as `multi_plane_from` and leaves the first-order results unchanged. Item 1 is superseded by this.
1. **Bent path.** Let the prediction evaluate each perturber where the central ray crosses its plane. The Science project `galaxy_sightlines` does this with `recentred` in `raytrace/render.py`. Decide in the plan whether this is an option or a new default, and whether the products of matrices are included too.
2. **Document reduced shear** in `LineOfSightPrediction` and the line-of-sight fields: the prediction is unreduced, a fit gives the reduced shear, and `convergences_from` gives the kappa which relates them.
3. **`MassSheetFrame` docs (PyAutoGalaxy).** They say the physical shear is lambda0 times that of the frame. With a foreground shear the relation is gamma = [lambda0 gamma'_los + 2 (1 - lambda0) gamma_od] / [1 + (1 - lambda0) |gamma_od|^2]. It is derived and tested in the script above. Leaving out the second term gave an error of 0.015 there.

## Seam

Ready to start: autolens_workspace_test#394 merged on 2026-12-17. Independent of `effective_los_shear_weak_lensing_minimal_frame.md`.
