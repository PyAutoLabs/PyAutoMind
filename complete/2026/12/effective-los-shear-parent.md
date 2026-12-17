## effective-los-shear-parent
- completed: 2026-12-17
- summary: |
    Parent prompt of the line-of-sight shear model, retired because its three slices have shipped. The work is in their records: `complete/2026/12/effective-los-shear.md` (the fields and ray tracing, PyAutoLens#929), `complete/2026/12/los-shear-prediction.md` (the prediction from perturbers, PyAutoLens#931) and `complete/2026/12/los-shear-matched-mocks.md` (matched mocks, fits and the migration recipe, autolens_workspace_test#395).
    Two follow-ups are open: `draft/feature/autolens/effective_los_shear_bent_light_path.md` and `draft/feature/autolens/effective_los_shear_weak_lensing_minimal_frame.md`.

## Original prompt

# Effective line-of-sight shear for lens modelling and simulations

Type: feature
Target: PyAutoLens
Repos:
- PyAutoLens
- PyAutoGalaxy
Difficulty: large
Autonomy: supervised
Priority: high
Status: draft
Consequence: judge
Witness: Ray and rendered-image parity in the external-shear limit, and an independent multi-plane injection test with nonzero foreground distortion.
Lane: local-dev
Filed: 2026-12-15

## Scientific contract

Support one effective spin-2 LOS shear (two real components) as an
alternative to ExternalShear. Preserve the existing API and old results.
Use Fleury, Larena & Uzan (2021) and Hogg et al. (arXiv:2501.16292,
section 2 and the two prescriptions in section 3). Distinguish a physical
prediction from a freely fitted coefficient. Do not present the reduced
case as Hogg's full five-parameter minimal model.

1. Audit the current tracer, ExternalShear and the local Science project
   development/galaxy_sightlines/shearbudget/tidal.py plus its population
   and ray-tracing callers. The latter already compute the first-order
   prediction. Reuse validated conventions and put reusable physics in
   the library. Keep production imports independent of Science.
2. Compute gamma_LOS = gamma_od + gamma_os - gamma_ds componentwise to
   first order. For general tidal matrices use A_od @ inv(A_ds) @ A_os
   in the transformed source plane and the gradient of psi(A_od theta),
   including the transpose on the output deflection. Implement with the
   library's (y,x) ordering, origin, sign and distance conventions. Specify
   the source transformation and the treatment of convergence and rotation.
   Do not mix reduced and unreduced shear. Report physical shear after
   undoing any mass-sheet normalisation.
3. Fit only one shear pair by default. With foreground fixed to identity,
   zero convergence and rotation this must reproduce ExternalShear for
   the same effective potential. Reuse its implementation in that limit.
   Do not fit both uniform terms together. Support independently supplied
   fixed foreground distortion for controlled comparisons. Unknown
   foreground cannot in general be inferred from the net shear. Document
   what is lost, and keep fitting extra foreground or rotation parameters
   out of the default. Avoid claiming that relabelling a coefficient
   yields a second independent measurement.
4. Use the same mapping for simulation and fitting. Demonstrate matched
   mocks with ordinary shear, effective shear and fixed nonzero foreground.
   Keep full multi-plane ray tracing as independent truth. Never add the
   same perturbers twice. Save the true plane terms, effective prediction,
   frame and approximation order. Provide the call-site migration recipe
   for galaxy_sightlines and internal_shear including zero-LOS controls.

## Acceptance

- Test zero, pure foreground, pure background, lens-plane and cancelling
  perturbers, noncommuting matrices, rotated axes and reflected coordinates.
  Check units and redshift ordering. Compare against independent matrix
  arithmetic and multi-plane rays in the weak, distant perturber limit.
  Verify scaling of errors as perturbations shrink.
- Verify equal rays, images and likelihoods versus ExternalShear in the
  common limit. Verify the foreground correction with a noncircular lens
  at nonzero centre and demonstrate the failure of a simple additive term
  there. Exercise NumPy and JAX including JIT, gradients, serialisation
  and parameter count. Include a simulated fit and physical-frame round
  trip with the stars + gNFW frame once available.
- Record tested versions and quantitative residuals. If separate library
  changes are needed, slice along repository boundaries and keep the
  simulation and integration checks as completion requirements.
