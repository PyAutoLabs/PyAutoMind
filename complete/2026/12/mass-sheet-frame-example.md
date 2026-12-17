## mass-sheet-frame-example
- issue: https://github.com/PyAutoLabs/autolens_workspace/issues/750
- completed: 2026-12-17
- workspace-pr: https://github.com/PyAutoLabs/autolens_workspace/pull/751
- summary: slice 4 of the stars-gnfw epic. `scripts/imaging/features/advanced/mass_stellar_dark/mass_sheet_frame.py` and its simulator: search 1 fits the lens light, search 2 fits stars + gNFW in a `MassSheetFrame` with a shared `f_dm`, then the result is converted to physical units with intervals.
- witness: passed. Full run on a laptop CPU: f_dm 0.506 (95% 0.481 to 0.534) for 0.50; inner slope 1.23 (1.10 to 1.37) for 1.30; all ten quantities inside their 95% interval. One noise realisation. Targeted smoke passed, CI smoke green.
- found: the `effective_einstein_radius` latent took about 11 minutes to compile for a `Sersic` mass. Cause and fix: PyAutoLabs/PyAutoGalaxy#873, PR PyAutoLabs/PyAutoGalaxy#874 (open at this close-out).
- left: once that fix is released, shorten the `__Run Time__` note in the example, which tells users to expect the wait.
- next in the epic: slice 3 (physical-units profiles), then slice 5 (user-facing migration).

## Original prompt

# Workspace example

Type: feature
Target: autolens_workspace
Repos:
- autolens_workspace
Autonomy: supervised
Priority: high
Status: active
Epic: stars-gnfw-lens-model-in-the-mass
Phase: 4
Witness: the example runs in smoke and recovers the input dark-matter fraction inside its 95% interval.
Lane: any
Filed: 2026-11-25
Issue: https://github.com/PyAutoLabs/autolens_workspace/issues/750
Issued: 2026-12-16

Simulate a stars + gNFW lens, fit it in the frame (the general frame around the aperture-normalised Sérsic and gNFW, `f_dm` shared by compound priors, the frame-unit shear and source priors), convert the result back to physical units (M*, M200).

The model shares `f_dm` through compound priors, so this slice also waits for the fix of `complete/2026/11/a-compound-prior-model-reloaded-from-model.md` (merged PyAutoFit#1810 on 2026-11-27, awaiting release); do not ship the project's `with_stable_prior_order` workaround. Model composition and the frame-unit priors: the epic prompt's "Assessment" section.

## Approved plan (human, 2026-12-16)

Approved in chat; do not re-plan. Effective level: supervised; merge mode: human /prm. Slices 1 and 2 and PyAutoFit#1810 are merged. The PyAutoGalaxy M200 fix (https://github.com/PyAutoLabs/PyAutoGalaxy/issues/863) merges first.

In `scripts/imaging/features/advanced/mass_stellar_dark/`:
- `mass_sheet_frame_simulator.py`: a bright-source stars + gNFW lens in physical units, its own dataset.
- `mass_sheet_frame.py`: search 1 fits the lens light with a simple mass model; search 2 fixes that light and fits stars + gNFW in `MassSheetFrame`, `f_dm` shared by compound priors; then physical shear, source position, stellar mass and M200 with intervals.
- Guidance: use the frame for the inner slope or the stars / dark matter split; it removes a bias and adds no information; time delays come from `physical`; free lens light in the frame is untested; `scale_radius` is fixed and M200 extrapolates far beyond the arcs.
- README and `start_here.py` links, the two `mass_sheet_frame_*` keys in `config/latent.yaml`, a smoke entry, regenerated notebooks.

Checks: smoke skips the sampling, so the Witness is a full run of the finished example (f_dm inside its 95% interval) plus a smoke pass.

Pilot (one noise realisation, 0.05 arcsec pixels): f_dm 0.505 (0.477 to 0.534) for 0.50; slope 1.24 (1.10 to 1.36) for 1.30; best-fit physical shear (-0.0195, 0.0295) for (-0.020, 0.030). Searches took 35 and 18 minutes on a busy laptop.

## Seam

Slice 4 of 5 of `draft/feature/autogalaxy/stars_gnfw_lens_model_in_the_mass.md` (epic `stars-gnfw-lens-model-in-the-mass`): owns autolens_workspace; after slice 3 (Physical-units profiles); before slice 5 (User-facing migration); needs slice(s) 2 merged first. One unattended run; reviewed against its own witness; revertible on its own PR(s).
