# Ray tracing and shear prediction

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
Witness: the difference between the fields and full multi-plane ray tracing of weak, distant perturbers, with a nonzero foreground, falls as the square of the shear; images and likelihoods equal those of ExternalShear in the common limit.
Lane: local-dev
Filed: 2026-12-16

Teach the tracer to evaluate a lens plane through a coupled line-of-sight field, for one lens plane and one source plane, and raise for anything else. Predict the plane terms and gamma_LOS from a list of perturbers, with a guard against counting one twice. Save the true plane terms, the prediction, the frame and the approximation order.

Start from these facts, found in slice 1:

- `Tracer` sums its members' deflections, so a coupled field (the full field, or the minimal field with `shear_od`) raises until this slice. Use the field's `plane_` methods, or evaluate the plane as a `Galaxies`.
- `autolens/jax/registration.py` keeps the redshift static only for `MassField` itself. The two subclasses need the same.
- The full field, and any `omega_los`, has no potential in general, so potential plots and time delays raise.
- Three `ExternalShear` fields in front of, at and behind the lens already match the full model to second order in the shears.

## Seam

Slice 2 of 3 of `draft/feature/autolens/effective_los_shear.md` (epic `effective-los-shear`): owns PyAutoLens; after slice 1 (PyAutoGalaxy#857) has merged; before slice 3.
