- issue: https://github.com/PyAutoLabs/autolens_visualization/issues/27
- completed: 2026-12-23
- workspace-pr: https://github.com/PyAutoLabs/autolens_visualization/pull/28
- summary: the multi-wavelength joint figures (two F814W and two F160W exposures, red-centred source in a bluer disk). Eyes review passed by the human 2026-12-22.
- the figures were rendered with the library branches of PyAutoGalaxy#906 and PyAutoLens#971. A re-render with release 2026.12.23.1, which lacks them, would bring the old faults back.

## Original prompt

# Joint inversion phase 8a: multi-wavelength figures and their Eyes review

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
Witness: `gallery_build.py --check` passes with the new `multi_dataset_joint_colour` domain; the human's Eyes review passes
Review-minutes: 20
Unattended: ready
Lane: any
Epic: joint-inversion
Phase: 8a
Filed: 2026-12-22
Issued: 2026-12-22

Issue: https://github.com/PyAutoLabs/autolens_visualization/issues/27

Launched by the human with "Start phase 8" (2026-12-22, auto mode to open PRs). Design note D11 and D12.

Phase 8a of the joint-inversion epic: figures of a joint fit across two wavebands, and their Eyes review.

## Plan
- New domain `multi_dataset_joint_colour` in autolens_visualization: a true model, a simulator, a small tracked dataset and one producer, mirroring `multi_dataset_joint`.
- The dataset is the agreed instrument pair, HST F814W (0.05") and WFC3/IR F160W (0.13"), with two dithered exposures of each. This covers both cases in the epic: exposures of one band are summed, and bands are linked by a colour regularization.
- The simulated source has a red centre in a bluer disk, so its colour varies and the colour map has something to show.
- The producer renders every figure `VisualizerImagingJoint` writes, including `source_colour.png`. Gallery and manifest regenerated.

## Out of scope
`source_rgb.png` from the design note needs three bands and has no library code. Profiling (8b) and inference (8c) start only after the human's Eyes review of these figures passes.

Effective level: supervised; merge mode: human /prm.
