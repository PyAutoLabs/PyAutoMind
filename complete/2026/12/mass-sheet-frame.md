## Shipped

The mass-sheet frame, slice 2 of the stars + gNFW lens model: PyAutoLabs/PyAutoGalaxy#861 and PyAutoLabs/PyAutoLens#928 (issue PyAutoLabs/PyAutoGalaxy#858).

- `mp.MassSheetFrame(profile_list, mass_offset, theta_ap)` wraps any list of mass profiles and fits their mass-sheet transform. `lambda0`, `mass_scale`, `m_ap_physical` and `physical` convert back.
- `MassSheet.potential_2d_from` now respects `centre`; sheets at the origin are unchanged.
- `PositionsLH` and `Result.positions_threshold_from` work in physical units for a lens with a frame. The traced separation is multiplied by lambda_0; dividing the threshold, as the project did, makes the penalty 1 / lambda_0 too large. Two frames in a tracer raise a `SetupException`, which stops a fit.
- Latents `mass_sheet_frame_lambda0` and `mass_sheet_frame_m_ap_physical`, off by default.
- A Nautilus fit of a simulated power law with shear gave slope 2.163 (3 sigma 2.136 to 2.190) for a truth of 2.15, with the centre and ellipticity of the lens fixed. No stars + gNFW fit has been run with the library version: that is slice 4.

PyAutoGalaxy suite 3108 passed, 4 skipped; PyAutoLens 1367 passed, 1 xfailed; CI green on both.

Known limit, documented: `PointSolver(magnification_threshold=...)` acts on the magnification of the fitted lens, lambda_0^2 times the physical one, so automatic positions from a frame fit can lose faint images.

- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/861
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/928

## Original prompt

# The mass-sheet frame

Type: feature
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
- PyAutoLens
Autonomy: supervised
Priority: high
Status: draft
Epic: stars-gnfw-lens-model-in-the-mass
Phase: 2
Witness: unit tests show, on NumPy and JAX, for the frame around stars + gNFW and around an elliptical power law: a grid traces to `centre + (source-plane grid of the physical lens - centre) / lambda_0` to 1e-10; the mean convergence inside `theta_ap` is `1 + mass_offset` and the ring convergence at `theta_ap` is zero at `mass_offset = 0`, both to 1e-6; a circular power law gives `lambda_0 = (slope - 1) / 2` to 1e-6; changing the power law's `einstein_radius` leaves the frame's deflections unchanged to 1e-10; and `PositionsLH` gives the same penalty for a frame lens as for its physical lens (the physical view, with the shear times `lambda_0`).
Lane: any
Filed: 2026-11-25
Issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/858
Issued: 2026-12-16

The general `MassSheetFrame` of the epic prompt's "Assessment" section (settled 2026-11-26: a profile wrapping a list of mass profiles; the composite is not built), its λ₀ and `mass_scale`, the physical view and attributes, and the positions penalty evaluated in physical units (see the approved plan).

The design question is closed: do not reassess it. Read the epic prompt's "Assessment" section first; it gives the algebra, where the object lives, what was checked numerically and what goes with the frame. The sketch it was checked with is `~/Science/Science/scratch/mass_sheet_frame_assessment/general_frame_check.py` (a sketch, not library code).

Also list slice 1's new profiles in PyAutoLens `docs/api/mass.rst` (PyAutoGalaxy#856 could only update its own docs).

## Approved plan (human, 2026-12-16)

Approved in chat; do not re-plan. Effective level: supervised; merge mode: human /prm. PyAutoGalaxy PR first, then PyAutoLens. PyAutoGalaxy#856 merged 2026-12-16.

Names: `MassSheetFrame(profile_list, mass_offset, theta_ap)`; `mass_offset` is the epic prompt's `eps`.

PyAutoGalaxy:
- `profiles/mass/sheets/mass_sheet_frame.py`: deflections, convergence and potential through `profile_sum`; lambda_0 computed inside the lensing methods, not the constructor. The sheet's potential is written about the centre. Not a `Basis` or `LightProfile` subclass.
- `lambda0`, `mass_scale`, `m_ap_physical`, and `physical` (a mass profile of mass_scale x the wrapped sum).
- `mass_angular_within_circle_from` from ring deflections, and `average_convergence_of_1_radius` working on it: the inherited versions fail on a wrapper.
- Fix `MassSheet.potential_2d_from`: it ignores `centre`, so off-centre it disagrees with its own deflections. Only off-centre sheets change.
- `ag.mp` export, priors (`mass_offset` U(-1, 1)), labels, API docs, golden identity file (additions only).

PyAutoLens:
- `PositionsLH`: multiply the traced separation by lambda_0 and compare with the threshold as given, in the penalty and in `positions.info`. Dividing the threshold by lambda_0 (the project's `FramePositionsLH`) makes the penalty 1 / lambda_0 too large. No frame: unchanged, pinned by a test. More than one frame in a tracer: raise.
- `Result.positions_threshold_from`: the same conversion.
- lambda_0 and the physical aperture mass as `LATENT_FUNCTIONS` entries, off by default. `latent_parameters` cannot do it: it sees only a component's own parameters.
- API docs: the frame and slice 1's new profiles.

Docs: shear U(-0.6, 0.6) and source centre U(-3, 3) arcsec are in frame units; shear stays outside `profile_list`; fix one amplitude; power-law slope above about 1.2 (lambda_0 floor 0.02); fitted magnification is lambda_0^2 x physical; an `lmp` inside the frame gives the galaxy no light; how the frame differs from `MassSheet`; untested: pixelised sources, point-source fits, several lens planes, free lens light.

Docs, time delays (from the human's question, 2026-12-16): the frame is not the internal mass-sheet freedom (lambda_0 is not lambda_int; it describes the same physical lenses), external convergence stays a `MassSheet` or a (1 - kappa_ext) correction, and time delays must come from the physical lens: those computed from the frame are 1 / lambda_0 too large. Pin the scaling with a test.

Tests: the Witness, plus potential against deflections, save and load, a frame passed through `jit`, and both full unit suites. The stars + gNFW potential matches its deflections only to about 2e-3 (prototype; mostly the existing Sersic potential, it appears): set the tolerance for that and leave the Sersic alone.

## Seam

Slice 2 of 4 of `draft/feature/autogalaxy/stars_gnfw_lens_model_in_the_mass.md` (epic `stars-gnfw-lens-model-in-the-mass`): owns PyAutoGalaxy, PyAutoLens; after slice 1 (Building blocks); before slice 3 (Physical-units profiles); needs slice(s) 1 merged first. One unattended run; reviewed against its own witness; revertible on its own PR(s).
