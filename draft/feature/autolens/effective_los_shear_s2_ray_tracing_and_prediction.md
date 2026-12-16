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

Predict the plane terms and gamma_LOS from a list of perturbers, with a guard against counting one twice. Save the true plane terms, the prediction, the frame and the approximation order.

Ray tracing through the fields moved into slice 1 on 2026-12-16. The distance ratios and matrices are in `autolens/lens/line_of_sight/`.

## Seam

Slice 2 of 3 of `draft/feature/autolens/effective_los_shear.md` (epic `effective-los-shear`): owns PyAutoLens; after slice 1 (PyAutoLens#927) has merged; before slice 3.
