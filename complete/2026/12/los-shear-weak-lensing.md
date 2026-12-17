## los-shear-weak-lensing
- issue: https://github.com/PyAutoLabs/PyAutoLens/issues/933
- completed: 2026-12-17
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/935
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/935
- summary: |
    Merged on the human's command in chat; CI was green. `FitWeak` and `SimulatorShearYX` raise `LineOfSightException` for a tracer with a `LineOfSightMinimalField`, through the general `Tracer.has_true_source_plane`. `LineOfSightMinimalField.field_from(shear_ds)` returns the full field. This changes the behaviour of release 2026.12.17.1, which accepted the minimal field.
    The offset is (1 - kappa)(gamma_od - gamma_ds) to first order, with kappa the convergence of the lens at the galaxy, so it is a constant only far from the lens.
    Evidence: converting a field to its minimal form and back changes the shears only at third order. Full suite with PyAutoLens#934 merged in: 1509 passed, 1 xfailed.
    Strong and weak lensing together can constrain all three shears, so the docs recommend the full field for joint fits. An `ExternalShear` used as gamma_LOS has the same offset and is documented only.
    Limits: a minimal field in a hand-built `Galaxies` list is not caught by the simulator. With JAX, PyAutoFit wraps the error in a `SearchException` which adds unrelated advice.

## Original prompt

# Weak lensing is wrong by a constant shear for the minimal line-of-sight model

Type: feature
Target: PyAutoLens
Repos:
- PyAutoLens
Difficulty: medium
Autonomy: supervised
Priority: medium
Status: formalised
Consequence: judge
Epic: effective-los-shear
Witness: for a lens with known shears on the three sight lines, the weak-lensing shear predicted from the minimal model matches that of the full model to second order in the shears, or an exception is raised; the full model and lenses without a line-of-sight field are unchanged.
Lane: local-dev
Filed: 2026-12-16
Issue: https://github.com/PyAutoLabs/PyAutoLens/issues/933
Issued: 2026-12-17

## Request (verbatim, 2026-12-16)

> intake a mind prompt to do this properly in the future, Weak lensing has no guard. The full model is right, but the reduced model's shears are off by a constant, γ_od − γ_ds, which is about 0.05 in my test. Using an ExternalShear for γ_LOS already has the same problem, so I'd document it, same for 2.

(Item 2 is `draft/bug/autogalaxy/einstein_radius_sums_spurious_multi_plane_loops.md`.)

## Problem

`LineOfSightMinimalField` describes the source in a transformed frame, beta~ = M beta with M = A_od^T inv(A_ds). Strong lensing cannot tell the two frames apart, because the source is unknown. Weak lensing can: background galaxies are randomly oriented in the true frame, so `FitWeak` and `SimulatorShearYX` predict shears which are wrong by a constant, gamma_od - gamma_ds to first order. Measured against the full model, the offset was about 0.05 for shears of 0.02 to 0.04.

`LineOfSightField` (the full model) gives the right shears, up to a second-order rotation. An `ExternalShear` whose value is meant as gamma_LOS has the same offset as the minimal field, and has always been accepted.

The human chose on 2026-12-16 to document this in PyAutoLens#929 and solve it properly here.

## Decided (plan approved by the human, 2026-12-17)

`FitWeak` and `SimulatorShearYX` raise for a `LineOfSightMinimalField` and point to the full field. `LineOfSightMinimalField.field_from(shear_ds)` converts to it. An `ExternalShear` is documentation only. Joint strong and weak fits should use the full field: strong lensing alone leaves two of its nine parameters unconstrained, and strong plus weak constrains all of them. The weak-lensing modules ask the tracer a general question and do not import line-of-sight fields.

## To decide in the plan

- The minimal model does not hold gamma_ds, so the true frame cannot be recovered from it alone. Options: a free constant shear in the weak-lensing fit, fitted or marginalised; an optional `shear_ds` used only to convert the frame; or an exception which points to the full field.
- Whether joint strong and weak fits should simply use the full field, and what they can then measure.
- How to treat an `ExternalShear` used as gamma_LOS: documentation only, or a warning. The code cannot know what the user means by it.
- Keep the design of PyAutoLens#929: the weak-lensing modules should not import or test for line-of-sight fields.

## Seam

Follow-up to slice 1 of `complete/2026/12/effective-los-shear-parent.md` (PyAutoLens#927), which has merged. Independent of slices 2 and 3.
