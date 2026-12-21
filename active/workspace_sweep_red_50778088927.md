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
