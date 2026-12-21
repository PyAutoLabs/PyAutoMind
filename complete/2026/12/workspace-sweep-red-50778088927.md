## workspace-sweep-red-50778088927
- issue: https://github.com/PyAutoLabs/autolens_workspace_test/issues/398
- completed: 2026-12-21
- workspace-pr: https://github.com/PyAutoLabs/autolens_workspace_test/pull/399
- workspace-pr: https://github.com/PyAutoLabs/autofit_workspace_test/pull/132
- approved: human 2026-12-21 in chat ("Fix the sweep first", then "Approve and override"); merged by human "Run /prm on both"
- heart: organism Heart RED; human dev override "Approve and override"; scoped dev-ship gate GREEN at ship, override not exercised
- summary: The red workspace sweep (PyAutoHeart run 50778088927) had two causes. (1) PyAutoArray#756 (correct: adaptive rectangular meshes zero the true guard ring) shifted 12 autolens_test values; reverting only #756 restored every pin. Fix: re-pinned 10 likelihoods, mesh_magnification BilinearAdaptImage widened 1% -> 2%, interferometer rectangular_mge mass check +5% -> +10% with the 0.02 floor kept (measured response 0.030, a thin margin that has eroded from ~0.1 since the 2026-08 audit). (2) jax 0.12.2 removed jax._src.tree_util._registry; autofit_test pytrees.py now uses public tree_flatten/tree_unflatten with a treedef_is_leaf guard. Lesson: a cloud Growth worker shipped a value-changing library fix (#756) with no workspace_test re-pin, and the sweep caught it a day later. Follow-ups filed: draft/bug/autolens_workspace_developer/jax_profiling_pixelization_pins_after_756.md, draft/maintenance/autolens_profiling/rectangular_pinned_drift_after_756.md, draft/research/autoarray/adaptive_mesh_magnification_after_guard_ring_fix.md.

## Original prompt

# Workspace sweep red on main: run 50778088927

Type: bug
Target: autolens_workspace_test
Repos:
- autolens_workspace_test
- autofit_workspace_test
Difficulty: medium
Autonomy: supervised
Priority: high
Status: draft
Filed: 2026-12-21
Issued: 2026-12-21
Issue: https://github.com/PyAutoLabs/autolens_workspace_test/issues/398
Consequence: judge

## Finding

The cloud workspace sweep (`workspace-smoke.yml` on `PyAutoLabs/PyAutoHeart`) concluded `failure` on `main`: https://github.com/PyAutoLabs/PyAutoHeart/actions/runs/50778088927

Failing workspaces: `autofit_test`, `autolens_test`

Failing scripts:
- `autofit_test`: `scripts/jax_assertions/pytrees.py` (failed)
- `autolens_test`: `scripts/imaging/jax_likelihood/rectangular.py` (failed)
- `autolens_test`: `scripts/imaging/jax_likelihood/rectangular_dspl.py` (failed)
- `autolens_test`: `scripts/imaging/jax_likelihood/rectangular_dspl_rtu.py` (failed)
- `autolens_test`: `scripts/imaging/jax_likelihood/rectangular_mge.py` (failed)
- `autolens_test`: `scripts/imaging/jax_likelihood/rectangular_mge_rtu.py` (failed)
- `autolens_test`: `scripts/imaging/jax_likelihood/rectangular_rtu.py` (failed)
- `autolens_test`: `scripts/imaging/mesh_magnification.py` (failed)
- `autolens_test`: `scripts/interferometer/jax_likelihood/rectangular_mge.py` (failed)
- `autolens_test`: `scripts/multi_dataset/jax_likelihood/rectangular.py` (failed)
- `autolens_test`: `scripts/multi_dataset/jax_likelihood/rectangular_mge.py` (failed)
- `autolens_test`: `scripts/multi_dataset/jax_likelihood/rectangular_mge_rtu.py` (failed)
- `autolens_test`: `scripts/multi_dataset/jax_likelihood/rectangular_rtu.py` (failed)

Unattended merges are blocked on: PyAutoNerves, PyAutoFit, autofit_workspace_test, PyAutoArray, PyAutoGalaxy, PyAutoLens, autolens_workspace_test. A later green sweep on `main` clears the block, or `/clear-sweep` on a shift issue.

## Suspect PRs

Merged between the last green sweep (https://github.com/PyAutoLabs/PyAutoHeart/actions/runs/50605599099) and this run:

- `PyAutoArray`: [#755](https://github.com/PyAutoLabs/PyAutoArray/pull/755), [#756](https://github.com/PyAutoLabs/PyAutoArray/pull/756), [#757](https://github.com/PyAutoLabs/PyAutoArray/pull/757), [#758](https://github.com/PyAutoLabs/PyAutoArray/pull/758)
- `PyAutoLens`: [#947](https://github.com/PyAutoLabs/PyAutoLens/pull/947), [#948](https://github.com/PyAutoLabs/PyAutoLens/pull/948)

## What to do

Reverts are draft PRs opened for the human; nothing is reverted unattended. Bisect from a chat session: dispatch `workspace-smoke-pinned.yml` with its `commit_shas` input set to the SHAs to test (the red run's are in its `workspace-smoke-shas` artifact).

## Diagnosis (2026-12-21, attended chat)

All 12 autolens_test failures trace to PyAutoArray#756 alone (reverting only it restores every pin); #756 is correct and the workspace pins were never updated. autofit_test pytrees.py fails because jax 0.12.2 removed `jax._src.tree_util._registry`. Plan and Heart override: https://github.com/PyAutoLabs/autolens_workspace_test/issues/398
