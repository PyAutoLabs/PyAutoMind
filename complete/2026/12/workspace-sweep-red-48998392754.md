- completed: 2026-12-28
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/670

Retired on 2026-12-28 on the human's "yes" in chat (question 6 of PyAutoMind#670). No new work was needed.

- **Checked on 2026-12-27:** its three scripts (`interferometer/jax_likelihood/rectangular_dspl.py`, `interferometer/nufft.py`, `point_source/visualization/modeling_visualization_jit.py`) pass on `main` in smoke mode.
- **Later sweeps:** those of 21 to 25 December were green. Those of 26 and 27 December were red only for the double source plane scripts, whose reference values were updated in PyAutoLabs/autolens_workspace_test#407.

## Original prompt

# Workspace sweep red on main: run 48998392754

Type: bug
Target: autonerves
Repos:
- PyAutoArray
- PyAutoFit
- PyAutoGalaxy
- PyAutoLens
- PyAutoNerves
- autolens_workspace_test
Difficulty: medium
Autonomy: supervised
Priority: high
Status: draft
Filed: 2026-12-12
Consequence: judge

## Finding

The cloud workspace sweep (`workspace-smoke.yml` on `PyAutoLabs/PyAutoHeart`) concluded `failure` on `main`: https://github.com/PyAutoLabs/PyAutoHeart/actions/runs/48998392754

Failing workspaces: `autolens_test`

Failing scripts:
- `autolens_test`: `scripts/interferometer/jax_likelihood/rectangular_dspl.py` (failed)
- `autolens_test`: `scripts/interferometer/nufft.py` (failed)
- `autolens_test`: `scripts/point_source/visualization/modeling_visualization_jit.py` (failed)

Unattended merges are blocked on: PyAutoNerves, PyAutoFit, PyAutoArray, PyAutoGalaxy, PyAutoLens, autolens_workspace_test. A later green sweep on `main` clears the block, or `/clear-sweep` on a shift issue.

## Suspect PRs

Merged between the last green sweep (https://github.com/PyAutoLabs/PyAutoHeart/actions/runs/48609466235) and this run:

- `PyAutoArray`: [#734](https://github.com/PyAutoLabs/PyAutoArray/pull/734), [#736](https://github.com/PyAutoLabs/PyAutoArray/pull/736), [#739](https://github.com/PyAutoLabs/PyAutoArray/pull/739), [#740](https://github.com/PyAutoLabs/PyAutoArray/pull/740), [#741](https://github.com/PyAutoLabs/PyAutoArray/pull/741)
- `PyAutoFit`: [#1847](https://github.com/PyAutoLabs/PyAutoFit/pull/1847), [#1849](https://github.com/PyAutoLabs/PyAutoFit/pull/1849), [#1851](https://github.com/PyAutoLabs/PyAutoFit/pull/1851), [#1852](https://github.com/PyAutoLabs/PyAutoFit/pull/1852), [#1854](https://github.com/PyAutoLabs/PyAutoFit/pull/1854), [#1853](https://github.com/PyAutoLabs/PyAutoFit/pull/1853), [#1855](https://github.com/PyAutoLabs/PyAutoFit/pull/1855)
- `PyAutoGalaxy`: [#843](https://github.com/PyAutoLabs/PyAutoGalaxy/pull/843), [#845](https://github.com/PyAutoLabs/PyAutoGalaxy/pull/845), [#846](https://github.com/PyAutoLabs/PyAutoGalaxy/pull/846), [#847](https://github.com/PyAutoLabs/PyAutoGalaxy/pull/847)
- `PyAutoLens`: [#916](https://github.com/PyAutoLabs/PyAutoLens/pull/916), [#917](https://github.com/PyAutoLabs/PyAutoLens/pull/917), [#918](https://github.com/PyAutoLabs/PyAutoLens/pull/918), [#919](https://github.com/PyAutoLabs/PyAutoLens/pull/919), [#920](https://github.com/PyAutoLabs/PyAutoLens/pull/920)
- `PyAutoNerves`: [#225](https://github.com/PyAutoLabs/PyAutoNerves/pull/225), [#738](https://github.com/PyAutoLabs/PyAutoNerves/pull/738), [#226](https://github.com/PyAutoLabs/PyAutoNerves/pull/226)
- `autolens_workspace_test`: [#385](https://github.com/PyAutoLabs/autolens_workspace_test/pull/385), [#386](https://github.com/PyAutoLabs/autolens_workspace_test/pull/386)

## What to do

Reverts are draft PRs opened for the human; nothing is reverted unattended. Bisect from a chat session: dispatch `workspace-smoke-pinned.yml` with its `commit_shas` input set to the SHAs to test (the red run's are in its `workspace-smoke-shas` artifact).
