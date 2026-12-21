# Why did freeing the live bottom row move adaptive-mesh magnification further from the truth?

Type: research
Target: autoarray
Repos:
- PyAutoArray
- autolens_workspace_test
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-12-21
Consequence: judge

## Question

PyAutoArray#756 fixed which nodes the adaptive rectangular meshes zero. The guard cells (rows 0 and 1, columns 0 and n-1) are now zeroed, instead of a symmetric ring that zeroed up to 28 live pixels. The premise was verified on the mapping matrix. Yet on `autolens_workspace_test/scripts/imaging/mesh_magnification.py` every adaptive mesh moved further from the true magnification:

| mesh | before #756 | after #756 | tolerance |
|---|---|---|---|
| RTUAdaptImage | +0.08 % | -0.65 % | 1 % |
| BilinearAdaptImage | -0.57 % | -1.64 % | 1 % -> 2 % (widened in autolens_workspace_test#398) |
| BilinearAdaptDensity | -0.61 % | -0.88 % | 1 % |
| RTUAdaptDensity | -1.82 % | -2.51 % | 3 % |

## What to find out

Why freeing the heavily weighted bottom row lowers the magnification estimate. For example: is the bottom row partly outside the source, or does the area sum used for magnification now include cells it should not? Is the old tolerance calibration still meaningful? Report whether the magnification estimator, not #756, needs a change.

Diagnosis evidence (2026-12-21): the sweep_diag scratch of the attended chat that diagnosed PyAutoHeart run 50778088927.
