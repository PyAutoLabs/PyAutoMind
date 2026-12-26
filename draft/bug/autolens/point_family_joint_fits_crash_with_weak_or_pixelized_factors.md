# Joint fits using AnalysisPoint.list_from crash beside weak lensing or a pixelized dataset on JAX

Type: bug
Target: PyAutoLens
Repos:
- PyAutoLens
Themes:
- point-source
- weak-lensing
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: a `FactorGraphModel` of `AnalysisPoint.list_from` analyses evaluates beside a weak-lensing factor, a pixelized imaging factor and a pixelized interferometer factor, on NumPy and JAX, and equals the sum of the separate likelihoods.
Review-minutes: 15
Unattended: ready
Lane: any
Filed: 2026-12-26

Two crashes, both reproduced on `main` (0309492035d2), when point analyses built with `AnalysisPoint.list_from` share a `FactorGraphModel` with another kind of dataset:

1. **Weak lensing:** `TypeError: AnalysisWeak.log_likelihood_function() got an unexpected keyword argument 'shared'`. `autolens/weak/model/analysis.py:138` has no `shared` argument, unlike the other analyses. Separately built point analyses work.
2. **Pixelized imaging or interferometer, on JAX:** `AttributeError: 'PointFamilySharedState' object has no attribute 'source_plane_mesh_grid'`, from `imaging/fit_imaging.py:158` and `interferometer/fit_interferometer.py:288`. The point family's shared state is taken as the pixelization's. Imaging works on NumPy, or without a pixelization.

By reading only, `imaging/model/joint/fit.py:177` looks exposed to the second one too.

The common cause is that a factor receives shared state it does not recognise. A fix that makes each analysis ignore foreign shared state would cover both.

Source: cloud Remodelling shift, 2026-12-26; filed at the human's request.
