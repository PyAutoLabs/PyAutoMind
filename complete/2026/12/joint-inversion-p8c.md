- issue: https://github.com/PyAutoLabs/autolens_inference/issues/93
- completed: 2026-12-23
- workspace-pr: https://github.com/PyAutoLabs/autolens_inference/pull/94
- summary: the validation chain for `multi_dataset/delaunay_joint_colour` (HST F814W and WFC3 F160W), sharing its stage builders with the phase 4c chain. It runs end to end in test mode on numba, and on JAX with PyAutoArray#778.
- NOT done: the runs of record and the PyAutoInsight entry. They need a release with PyAutoArray#778, then the human's RAL go.

## Original prompt

# Joint inversion phase 8c: validation chain for the multi-wavelength likelihood

Type: feature
Target: autolens_inference
Repos:
- autolens_inference
Themes:
- multi-band
- inference
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: the chain runs end to end in test mode on the laptop; lint.yml's checks and tests pass
Review-minutes: 15
Unattended: ready
Lane: any
Epic: joint-inversion
Phase: 8c
Filed: 2026-12-22
Issued: 2026-12-22

Issue: https://github.com/PyAutoLabs/autolens_inference/issues/93

Launched by the human with "Start phase 8" (2026-12-22, auto mode to open PRs), after 8a passed its Eyes review. Design note D12.

Phase 8c of the joint-inversion epic: a validation chain for the likelihood `multi_dataset/delaunay_joint_colour`, which phase 8b (PyAutoLabs/autolens_profiling#572) profiles.

## Plan
- The five SLaM stages of `multi_dataset/delaunay_joint` (#91), fitted to HST F814W and WFC3/IR F160W. Every stage is one `AnalysisImagingJoint` with a band per dataset: each band has its own light and its own source and regularization on one mesh.
- The colour regularization's coefficient and flux scale are free in both `source_pix` stages and fixed in `light[1]` and `mass_total[1]`, as in `autolens_workspace`'s `multi_dataset/features/slam/joint.py`.
- The datasets are simulated with the profiling cell's numbers.
- Leaf, family, catalogue entry and tests.

## Not here
Runs of record need a tagged release with colour regularization and the human's go for RAL.

Effective level: supervised; merge mode: human /prm.
