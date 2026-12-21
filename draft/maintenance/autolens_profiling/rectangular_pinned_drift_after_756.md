# autolens_profiling rectangular: refresh pinned values after PyAutoArray#756

Type: maintenance
Target: autolens_profiling
Repos:
- autolens_profiling
Difficulty: small
Autonomy: supervised
Priority: low
Status: draft
Filed: 2026-12-21
Consequence: judge

## Finding

PyAutoArray#756 makes the adaptive rectangular meshes zero their true guard ring instead of a symmetric edge ring. This shifts every adaptive-mesh likelihood (autolens_workspace_test#398 re-pins the workspace_test ones).

The following scripts record `pinned_drift` for Heart's vitals scan rather than failing, so they will show drift until re-pinned:
- `scripts/imaging/rectangular/{likelihood_runtime, likelihood_runtime_numba, likelihood_breakdown}.py`
- `scripts/interferometer/rectangular/likelihood_runtime.py`

## What to do

On the next profiling run (RAL or GPU, not a long laptop run), confirm the drift equals the #756 shift. Then update the pinned values, citing #756.
