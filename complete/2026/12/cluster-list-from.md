Cluster usability 3.9: the cluster scripts in autolens_workspace and the HowToLens chapter 4 cluster tutorial build one `AnalysisPoint` per family with `al.AnalysisPoint.list_from(dataset_list=..., solver=..., fit_positions_cls=...)`; the factor graph, results and visualization stay per family. autolens_profiling's cluster script was switched too.

Merged: PyAutoLabs/autolens_profiling#557 (2026-12-13), PyAutoLabs/autolens_workspace#744 and PyAutoLabs/HowToLens#144 (2026-12-14, after PyAutoLabs/PyAutoLens#922 shipped in 2026.12.14.1). All four cluster scripts passed in test mode; both PRs' CI green at merge.

## Original prompt

---
type: feature
target: autolens_workspace
epic: cluster-usability
phase: 3.9
---

Issued: 2026-12-13

# Cluster usability 3.9: build the cluster tutorial's analyses with `AnalysisPoint.list_from`

After PyAutoLens#922 (3.8) merges and is released (or pinned), switch `autolens_workspace/scripts/cluster/start_here.py` (analysis list around lines 444–458) and any other cluster scripts that build one `AnalysisPoint` per family to `al.AnalysisPoint.list_from(dataset_list=..., solver=..., fit_positions_cls=...)`. The factor graph, results and visualization stay per family.

- Explain in the tutorial's prose, in a sentence or two, that `list_from` traces the lens model once for every family, so the compiled likelihood doesn't grow with the number of families.
- Re-time the tutorial with the 4c harness (`autolens_profiling/scripts/misc/cluster_scripts/`) before and after; Pandora's compile should drop (3.8 measured 205 → 23 s source plane, 262 → 38 s image plane in isolation).
- Mirror the change in any HowToLens or `*_workspace_test` cluster scripts.
