- completed: 2026-12-25
- issue: https://github.com/PyAutoLabs/autolens_workspace/issues/768
- workspace-pr: https://github.com/PyAutoLabs/autolens_workspace/pull/769 (merged 3d062f98d0)
- approved: merged on the human's message in chat, "make sure on all PyAuto repos all prs are merged up to tondate"
- release gate: met before merging. Release 2026.12.25.1 holds PyAutoArray#778.
- summary: new examples `multi_dataset/features/wavelength_dependence/pixelization.py` (g, r and I bands with a `ColourDifference`) and `multi_dataset/features/slam/joint.py` (the SLaM pipeline for two bands). At the true lens model the I-band source error falls from 0.155 to 0.029.
- known limits: no full-length search has been run. There is no example with many bands, because the coupled solve grows with the cube of their number.

## Original prompt

# Joint inversion phase 7: wavelength_dependence examples and SLaM

Type: feature
Target: autolens_workspace
Repos:
- autolens_workspace
Themes:
- multi-band
- pixelization
Difficulty: medium
Autonomy: supervised
Priority: high
Status: formalised
Consequence: judge
Witness: both new scripts run end to end in test mode against library main; the coupled fit of the example describes every band to its noise and gives a less noisy source in the faintest band than independent bands
Unattended: no
Lane: any
Epic: joint-inversion
Phase: 7
Filed: 2026-12-22
Issued: 2026-12-22
Issue: https://github.com/PyAutoLabs/autolens_workspace/issues/768

The human asked for this phase in auto mode ("auto mode 7", 2026-12-22) and accepted that the coupled solve is sped up later, through Pulse.

Phase 7 of the joint inversion epic: workspace examples for several wavebands whose sources are reconstructed together with a colour regularization.

## Plan
- `multi_dataset/features/wavelength_dependence/pixelization.py`: reconstructs the source in the g, r and I bands on one mesh with `FitImagingJoint` and `ColourDifference`, compares it to independent bands, then fits the lens model with `AnalysisImagingJoint`, with the coefficient and flux scales free.
- `multi_dataset/features/slam/joint.py`: the SLaM pipeline for two bands, every stage an `AnalysisImagingJoint`, with the colour regularization in the pixelized stages.
- `wavelength_dependence/modeling.py`: its shared-mesh section points to the joint reconstruction. The `start_here.py` and README pages list the new scripts.
- Notebooks, index files and smoke list.
- No 9-band example: the coupled solve is too slow on a CPU until phase 8b decides on a faster route.

Stacked on https://github.com/PyAutoLabs/autolens_workspace/pull/767 (phase 3), which merges first. Both need a library release holding PyAutoArray#774, PyAutoGalaxy#904 and PyAutoLens#968.

Effective level: supervised; merge mode: human /prm.
