- completed: 2026-12-31
- workspace-pr: https://github.com/PyAutoLabs/autolens_workspace/pull/778

Cloud shift 2026-12-31-pm (`batches/2026-12-31-pm.md`). Merged on the human's command in chat ("2 prm"). Reviewed by a separate agent.

- **What changed:** autolens_workspace has a primary beam example (`scripts/interferometer/features/advanced/primary_beam/start_here.py`). It fits a dataset with and without the beam, and says how to export a 2D beam image from CASA and when to leave the beam out. It is in the smoke tests.
- **Not done:** the copy in autogalaxy_workspace, `draft/docs/autogalaxy_workspace/interferometer_primary_beam_example_autogalaxy.md`.
- **Not verified:** a beam file exported by CASA itself.

## Original prompt

# Interferometer primary beam: workspace example and docs

Type: docs
Target: autolens_workspace
Repos:
- autolens_workspace
- autogalaxy_workspace
Difficulty: small
Autonomy: safe
Priority: medium
Parent: complete/2026/10/interferometer-primary-beam.md
Status: formalised
Consequence: glance
Witness: the new interferometer advanced example script runs end to end under the workspace smoke harness and shows a simulated dataset with a Gaussian primary beam fitted with and without the beam
Review-minutes: 3
Unattended: ready
Lane: any
Filed: 2026-10-21
Blocked-by: PyAutoArray release containing https://github.com/PyAutoLabs/PyAutoArray/pull/644

## What

Library feature shipped in PyAutoArray#644 (hub #35, @HRSAstro). Add an `interferometer/advanced/primary_beam.py` example to autolens_workspace (mirror in autogalaxy_workspace): simulate ALMA-like visibilities with `aa.primary_beam_gaussian_from(mask, frequency_hz, dish_diameter_m)` passed to the simulator, fit with `Interferometer(primary_beam=...)` and without, show the reconstructed source flux difference, and document the dataset `primary_beam` / `from_fits(primary_beam_path=)` API in the interferometer docs page. Note the numba route is skipped when a non-trivial beam is set.
