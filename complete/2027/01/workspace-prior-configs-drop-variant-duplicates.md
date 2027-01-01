- completed: 2027-01-01
- workspace-pr: https://github.com/PyAutoLabs/autogalaxy_workspace/pull/302
- workspace-pr: https://github.com/PyAutoLabs/autolens_workspace/pull/780
- workspace-pr: https://github.com/PyAutoLabs/autogalaxy_workspace_test/pull/148
- workspace-pr: https://github.com/PyAutoLabs/autolens_workspace_test/pull/413
- workspace-pr: https://github.com/PyAutoLabs/HowToGalaxy/pull/113
- workspace-pr: https://github.com/PyAutoLabs/HowToLens/pull/147

Cloud shift 2026-12-31-pm2 (`batches/2026-12-31-pm2.md`). Merged on the human's command in chat ("Prm and merge"). Reviewed by a separate agent.

- **What changed:** the duplicate light-profile priors are gone from six repositories, the two named here and the two test workspaces and both HowTo series. In each, 129 parameter entries became 2, 2, 6 or 2. Every (class, parameter) pair resolves to the same raw prior, also with the released libraries back to 2026.7.9.1.
- **For users:** a prior edited in `standard/` now also changes the linear and operated versions of that profile.
- **Not done:** 129 duplicates in `scripts/misc/aggregator/config` of autogalaxy_workspace_test, which the scripts there use as their own config.

## Original prompt

# Workspace prior configs: drop the variant entries that resolve identically without them

Type: maintenance
Target: workspaces
Repos:
- autogalaxy_workspace
- autolens_workspace
Difficulty: small
Autonomy: supervised
Priority: low
Status: draft
Consequence: glance
Witness: for each workspace, every (public profile class, parameter) pair resolves to an identical raw prior config (type, mean/sigma/limits, `limits`, `width_modifier`) through autonerves' `PriorConfigWrapper` (the workspace's `config/priors` layered over the installed libraries) before and after the deletions; the workspace smoke tests pass.
Review-minutes: 4
Lane: any
Filed: 2026-11-30

Follow-up of the profiles declare-once epic, slice 7 (PyAutoGalaxy#798 / PR #799, record `complete/2026/11/profiles-declare-once-s7-sum-priors.md`). That slice deleted the PyAutoGalaxy library's prior entries for the linear, operated and linear-operated light profiles that the prior lookup resolves identically without them: 131 parameter entries became 21. The workspaces carry their own copies of these files (`config/priors/light/linear`, `light/operated`, `light/linear_operated`), which the ledger left to a separate task. This is that task.

Method: the same greedy check as the library slice, run against the layered configuration a workspace actually uses. A workspace's config is searched across the whole class family before the library's, so a workspace entry is redundant only if the workspace's own parent entry, or the library's when the workspace has none, gives the identical raw dict. Keep any entry that differs, and list the kept ones in the PR (the library keeps the truncated `ell_comps` of the linear and operated Sersic, `sigma` of the operated and linear-operated Gaussians, and the linear shapelets).

Grep other repositories that ship a `config/priors` tree first (the `*_workspace_test` repos, HowTo series) and add them to `Repos:` if they carry the same files.
