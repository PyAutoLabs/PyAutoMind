# Joint inversion phase 2c: parity, shift-and-roll witness and timings in autolens_workspace_test

Type: feature
Target: autolens_workspace_test
Repos:
- autolens_workspace_test
Themes:
- multi-band
- pixelization
- jax-compile
- numba-cpu
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: in smoke, `scripts/multi_dataset/joint/parity.py` passes numpy against JAX (≤ 1e-6 relative) for N = 3, N = 1 against `AnalysisImaging`, and two bands against the factor graph; `scripts/multi_dataset/joint/shift_and_roll.py` passes the R5.6 witness; `scripts/multi_dataset/joint/mismatched_mesh.py` shows the raise.
Review-minutes: 30
Unattended: ready
Lane: any
Epic: joint-inversion
Phase: 2c
Filed: 2026-12-11
Issued: 2026-12-22

Phase 2c of the `joint-inversion` epic (`draft/feature/autoarray/joint_inversion_epic.md`). Phase 2 is split into 2a PyAutoGalaxy, 2b PyAutoLens and 2c autolens_workspace_test, issued in that order, one PR each. Read the design note's D3, D7, D7b, D8, D9, D10, D11, D11b, D12 and its "Locked API sketch" before planning. The design note is at https://github.com/PyAutoLabs/PyAutoArray/issues/733#issuecomment-7626706949 and was signed off by the human on 2026-12-11 (proposals P1–P5 accepted; multi-wavelength adapt image = reference band).

## Scope

Regression and witness scripts for the joint likelihood, next to the existing `scripts/multi_dataset/jax_likelihood/shared_preloads.py` and `dataset_model_parity_*.py`.

## Locked decisions implemented

- **Parity script (design note, phase 2 tests).**
  - N = 3 exposures: numpy against JAX figure of merit, ≤ 1e-6 relative.
  - N = 1 `AnalysisImagingJoint` against `AnalysisImaging`.
  - Two bands without colour regularization against a `FactorGraphModel` of `AnalysisImaging` using the D7b mesh.
  - Records compile time and per-call time for N = 2, 4 and 8 (printed and kept, not gated: D11b).
- **R5.6 witness (D8).**
  - Setup:
    - one lens and a Sersic source;
    - two datasets with offset `(0.037, −0.052)"` and roll 20°;
    - 0.1" pixels and different Gaussian PSFs;
    - peak S/N 50 and fixed seeds;
    - simulated with `SimulatorImaging.via_tracer_from(tracer, grid=grid.subtracted_and_rotated_from(offset, angle))`.
  - (a) Parametric: the true model gives χ²/N in [0.9, 1.1] per dataset. A negated rotation, a negated offset, or swapped y and x each give χ²/N > 1.5.
  - (b) Delaunay joint: `ln ε(correct) − ln ε(each wrong convention) > 100`, and `|ln ε(correct) − ln ε(same pair with zero shift and roll)|` within 3σ of the five-seed scatter. Measure the scatter once, record it in the script's docstring, and ask the human to confirm the thresholds in review.
- **Mismatched meshes.** Building two children on different meshes raises `InversionException`.

- **Rebuilding offset exposures from saved results (added 2026-12-22, asked for by the human).** Check whether `al.agg.FitImagingAgg` rebuilds a fit with a non-zero `DatasetModel` offset or rotation correctly.
  - Why: `agg_util.adapt_images_from` in PyAutoGalaxy calls `updated_via_instance_from` without the `dataset_model`, so the saved image-plane mesh may stay unshifted while the data grid moves. This is from reading only and nothing has been run.
  - Test: fit one exposure with a fixed offset and roll and a Delaunay mesh, save it, rebuild it with `FitImagingAgg`, and compare its log evidence with the live fit to 1e-8 relative. Repeat for the PyAutoGalaxy aggregator.
  - `al.agg.FitImagingJointAgg` (phase 2b) passed this check with offsets, so it is the reference.
  - If it fails, file the library fix as its own bug. Do not work around it in the script.

## Files

New:
- `scripts/multi_dataset/joint/{__init__,parity,shift_and_roll,mismatched_mesh,aggregator_offset}.py`
- smoke-list entries in the repo's smoke configuration (follow `AGENTS.md`)
- a simulator helper, if `scripts/multi_dataset/simulator.py` cannot be reused

## Out of scope

`autolens_workspace` examples (phase 3); profiling and inference (phase 4); the linear map (1b); colour (phases 5–7).
