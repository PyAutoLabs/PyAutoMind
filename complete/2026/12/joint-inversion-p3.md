- issue: https://github.com/PyAutoLabs/autolens_workspace/issues/766
- completed: 2026-12-23
- workspace-pr: https://github.com/PyAutoLabs/autolens_workspace/pull/767
- summary: the same-wavelength joint fit examples. The smoke tests pass with release 2026.12.23.1.

## Original prompt

# Joint inversion phase 3: same_wavelength examples in autolens_workspace

Type: feature
Target: autolens_workspace
Repos:
- autolens_workspace
Themes:
- multi-band
- pixelization
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: the same_wavelength scripts pass in smoke; the joint Delaunay fit of the simulated exposures has a normalized chi-squared near 1 and gives one source reconstruction
Review-minutes: 20
Unattended: ready
Lane: any
Epic: joint-inversion
Phase: 3
Filed: 2026-12-22
Issued: 2026-12-22

Phase 3 of the `joint-inversion` epic (`draft/feature/autoarray/joint_inversion_epic.md`), launched by the human with "do phase 3 and 4 in auto mode" (2026-12-22).

## Scope

- `scripts/multi_dataset/features/same_wavelength/simulator.py`: exposures with sub-pixel dithers and small rolls, whose transforms are written beside the data.
- `modeling.py`: fits all exposures with `al.AnalysisImagingJoint` and fixed `DatasetModel`s in place of a factor graph.
- `pixelization.py` (new): reconstructs one Delaunay source from all exposures.
- `start_here.py`, the feature README and the notebooks and catalogue follow.
- Documents that one zero point and surface-brightness units are the loader's job (D13).
- Fixes the mask loop in `modeling.py`, which masks the last exposure once per exposure.

## Gate

`AnalysisImagingJoint` is merged but unreleased, so the PR merges only after the next release of PyAutoArray, PyAutoGalaxy and PyAutoLens.
