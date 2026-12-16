## latent-smoke-mass-sheet-frame
- issue: https://github.com/PyAutoLabs/autolens_workspace_test/issues/392
- completed: 2026-12-16
- workspace-pr: https://github.com/PyAutoLabs/autolens_workspace_test/pull/393
- summary: |
    Merged 5c6eba5 on the human's command in chat. Three latent smoke scripts failed after PyAutoLens#928 added the latents `mass_sheet_frame_lambda0` and `mass_sheet_frame_m_ap_physical`. Both are now enabled in `config/latent.yaml`. `latent_variables_smoke.py` and `latent_integration_smoke_jax.py` fit a lens with a `MassSheetFrame` and require all 10 latents. `latent_integration_smoke.py` keeps its plain lens and checks that the two new keys are absent.
    The four latent scripts passed on fresh clones, and CI was green.

## Original prompt

# Latent smoke scripts fail since the MassSheetFrame latents

Type: bug
Target: @autolens_workspace_test
Filed: 2026-12-16
Issued: 2026-12-16
Issue: https://github.com/PyAutoLabs/autolens_workspace_test/issues/392
Lane: any
Difficulty: small
Autonomy: supervised
Consequence: judge
Witness: the four scripts in `scripts/misc/latent/` pass under the smoke profile on a fresh clone, against PyAutoLens main

Three scripts in `scripts/misc/latent/` fail against PyAutoLens main since PyAutoLens#928 added `mass_sheet_frame_lambda0` and `mass_sheet_frame_m_ap_physical` to `LATENT_FUNCTIONS`:

- `latent_variables_smoke.py`: "Library LATENT_FUNCTIONS keys drifted from the smoke expectation".
- `latent_integration_smoke.py` and `latent_integration_smoke_jax.py`: "config/latent.yaml no longer enables every entry in LATENT_FUNCTIONS".

Both latents are NaN for a lens without a `MassSheetFrame`, and a NaN latent is missing from the file on disk, so enabling them in `config/latent.yaml` is not enough: either a test lens needs a frame or the two keys are expected to be absent. Do not weaken the checks for the other latents.

Test on fresh clones. The local checkouts hold simulated datasets in an old format that raise `OrientationException`.

Found on 2026-12-16 while smoke testing `feature/effective-los-shear`, which is not the cause. Do not touch that worktree.
