- issue: https://github.com/PyAutoLabs/autolens_visualization/issues/25
- completed: 2026-12-22
- workspace-pr: https://github.com/PyAutoLabs/autolens_visualization/pull/26
- summary: `multi_dataset_joint` in autolens_visualization: 12 figures of a joint fit of four exposures.
- eyes-review: PASSED by the human 2026-12-22, including `fit_stack.png`.

## Original prompt

# Joint inversion phase 4a: same-wavelength figures and their Eyes review

Type: feature
Target: autolens_visualization
Repos:
- autolens_visualization
Themes:
- multi-band
- visualization
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: `gallery_build.py --check` passes with the new `multi_dataset_joint` domain; the human's Eyes review passes
Review-minutes: 20
Unattended: ready
Lane: any
Epic: joint-inversion
Phase: 4a
Filed: 2026-12-22
Issued: 2026-12-22

Phase 4a of the `joint-inversion` epic (`draft/feature/autoarray/joint_inversion_epic.md`), launched by the human with "do phase 3 and 4 in auto mode" (2026-12-22). Design note D11 and D12.

## Scope

- `autolens_visualization`: domain `multi_dataset_joint`: a true model, a simulator, a tracked dataset (4 Euclid-like exposures, 0.1", sub-pixel dithers, a 0.5 degree roll spread) and one producer rendering every `VisualizerImagingJoint` figure.
- `PyAutoEyes`: no change. `DOMAIN_ORDER` was removed; the dashboard lists every manifest domain alphabetically.

## Gate

The human's Eyes review of these figures must pass before 4b (profiling) and 4c (inference) start.
