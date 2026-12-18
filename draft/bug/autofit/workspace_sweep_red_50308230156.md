# Workspace sweep red on main: run 50308230156

Type: bug
Target: autofit
Repos:
- PyAutoFit
- autofit_workspace_test
Difficulty: medium
Autonomy: supervised
Priority: high
Status: draft
Filed: 2026-12-18
Consequence: judge

## Finding

The cloud workspace sweep (`workspace-smoke.yml` on `PyAutoLabs/PyAutoHeart`) concluded `failure` on `main`: https://github.com/PyAutoLabs/PyAutoHeart/actions/runs/50308230156

Failing workspaces: `autofit_test`

Failing scripts:
- `autofit_test`: `scripts/graphical/ep_conformance/ep_laplace.py` (failed)

Unattended merges are blocked on: PyAutoNerves, PyAutoFit, autofit_workspace_test. A later green sweep on `main` clears the block, or `/clear-sweep` on a shift issue.

## Suspect PRs

Merged between the last green sweep (https://github.com/PyAutoLabs/PyAutoHeart/actions/runs/50162902450) and this run:

- `PyAutoFit`: [#1874](https://github.com/PyAutoLabs/PyAutoFit/pull/1874), [#1875](https://github.com/PyAutoLabs/PyAutoFit/pull/1875), [#1877](https://github.com/PyAutoLabs/PyAutoFit/pull/1877), [#1881](https://github.com/PyAutoLabs/PyAutoFit/pull/1881)
- `autofit_workspace_test`: [#124](https://github.com/PyAutoLabs/autofit_workspace_test/pull/124), [#125](https://github.com/PyAutoLabs/autofit_workspace_test/pull/125), [#127](https://github.com/PyAutoLabs/autofit_workspace_test/pull/127)

## What to do

Reverts are draft PRs opened for the human; nothing is reverted unattended. Bisect from a chat session: dispatch `workspace-smoke-pinned.yml` with its `commit_shas` input set to the SHAs to test (the red run's are in its `workspace-smoke-shas` artifact).
