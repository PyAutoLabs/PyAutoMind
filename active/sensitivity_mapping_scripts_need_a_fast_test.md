# Sensitivity mapping scripts need a fast test mode so release validation does…

Type: feature
Target: autolens_workspace
Repos:
- PyAutoFit
- autolens_workspace
- PyAutoHeart
Difficulty: medium
Autonomy: safe
Priority: normal
Status: formalised
Issued: 2026-12-08
Consequence: judge
Witness: every sensitivity script in autolens_workspace (imaging, interferometer and group subhalo/sensitivity, plus slam_source_parametric and slam_source_pixelized) finishes under the release profile (PYAUTO_TEST_MODE=1, real fit output and visualization) in under 300 s on the Heart Release Integrate runner
Review-minutes: 9
Unattended: ready
Lane: any

Sensitivity mapping scripts need a fast test mode so release validation does not run the full grid

Type: feature
Target: autolens_workspace
Repos: autolens_workspace, PyAutoFit
Difficulty: medium
Consequence: judge
Lane: any
Witness: every sensitivity script in autolens_workspace (imaging, interferometer and group subhalo/sensitivity, plus slam_source_parametric and slam_source_pixelized) finishes under the release profile (PYAUTO_TEST_MODE=1, real fit output and visualization) in under 300 s on the Heart Release Integrate runner

Human (health chat, 2026-12-08): "my gut feeling is we need Sensitivity mapping to have a FAST / TEST mode type script" and "certainly in autolens_workspace these should have a test mode type skip".

Evidence: af.Sensitivity (PyAutoFit autofit/non_linear/grid/sensitivity/) has no test-mode handling. PYAUTO_TEST_MODE=1 only cuts each Nautilus search's iterations, so a release run still builds every grid cell, and every cell pays a full JAX jit compile plus full fit output and visualization. The group example added on 2026-12-06 (scripts/group/features/advanced/subhalo/sensitivity/start_here.py, number_of_steps=3, so 1 base fit + 18 cell fits) ran past the 1800 s cap locally under the release profile after only 2 fits: base search about 2 min, then about 11 min writing results and visualization, then the first cell spent 288 s in jit compile. The imaging sibling (number_of_steps=2) passes Release Integrate in 78 s on CI but ran over 1200 s on the laptop, so laptop timings are not a proxy for CI; the risk is that any sensitivity script with a larger grid or heavier model sits near the cap. The H0/Om0 crash that hid this is fixed separately (autolens_workspace#737 / #738).

Options (human picks at start_dev; recommendation first):
1. Library: under PYAUTO_TEST_MODE >= 1, af.Sensitivity runs a reduced grid (for example one cell, or number_of_steps capped at 1 per dimension) and logs that it did so; real runs are unchanged. Covers every sensitivity script and future ones with no per-script code. Library first, then confirm the workspace scripts.
2. Workspace: each sensitivity script declares a reduced grid for test mode through the workspace's existing in-file ENV / profile mechanism. No library change, but every script must remember it.

Also check whether per-cell fit output and visualization in test mode is what costs most, and whether skipping it in test mode is acceptable under the release-fidelity rule in PyAutoHeart docs/release_validation.md. Do not add no_run.yaml or profile override entries to get under the cap.

<!-- formalised by the Intake (Conception) Agent on 2026-12-08 from user-intake -->
