## cluster-stacked-deflections
- issue: https://github.com/PyAutoLabs/PyAutoLens/issues/972
- completed: 2026-12-24
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/907 (merged 5d8d0a1437)
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/973 (merged 30d23e2842)
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/907
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/973
- related-pr: https://github.com/PyAutoLabs/PyAutoPulse/pull/120 (Pulse hand-off, independent; its state was not checked at close-out)
- approved: merged on the human's message "yes, merge #907 then #973", before the RAL timings were read
- summary: A cluster's same-type dPIE deflections and Hessian are evaluated in one batched call shared by all families, and the certified solver's starting-grid check tests each point only against triangles at its height (40.2 s to 0.2-0.4 s on 24,157 triangles). No galaxy is dropped and no triangle skipped.
- merge: `main` was merged into both branches on 2026-12-24. The one conflict, in `test_analysis_point_family.py`, was with main's side-by-side JAX checks: the cluster check is now `_check_cluster`, with a process of its own. PyAutoGalaxy's branch had to be updated too, because CI pairs same-named branches and PyAutoLens main needs newer PyAutoGalaxy changes; without it one joint-fit test retries forever.
- checks: CI green on both. Full suites on the merged code: PyAutoGalaxy 3822 passed, PyAutoLens 1681 passed. The merged mains equal the tested trees.
- NOT shown yet: the "done when" timings on Pandora and MACS J0416. RAL jobs 425172 (A100) and 425175 (CPU) were submitted 2026-12-23. Reading them is filed: `draft/research/autolens/cluster_stacked_deflections_ral_timings.md`.
- worktree: `~/Code/PyAutoLabs-wt/cluster-stacked-deflections` on the laptop is not removed (this close-out ran in the cloud).

## Original prompt

---
type: feature
target: autolens
epic: cluster-usability
---

# Cluster likelihood compile time: stack the profiles at the observed positions

Filed: 2026-12-23
Issued: 2026-12-23

Requested by the human in PyAutoLens#969 ("profile where compile time goes, but file a fix as its own task").

**Measured (RAL, 2026-12-22, main with PyAutoLens#966).** The full MACS J0416 image-plane likelihood compiles in 250-281 s on an A100 and 120-152 s on 12 CPUs, plus 36-51 s of tracing. The certified solver alone compiles in 3 s. The 8-family likelihood holds about 320,000 StableHLO operations; the solver alone about 15,000.

**Cause (from the trace profile and that difference).** `PointFamilySharedState` (`autolens/point/model/family.py`) sums `galaxy.deflections_yx_2d_from` over the lens galaxies in a Python loop, once for the deflections and once more inside `LensCalc.hessian_from`: 444 calls on MACS, 382 on Pandora. Each galaxy becomes its own block of operations. The certified solver stacks its profiles into arrays instead.

**Idea.** Evaluate same-type profiles as one stacked (vmapped) call, for the deflections and the Hessian.

**Second, smaller cost.** The solver's lattice coverage check (`certified/lattice.py`, `assert_covers`) takes 9-13 s of tracing under the profiler, once per plan. Make it cheaper or cache its result without weakening it.

**Done when** compile time falls clearly on MACS 8, MACS 88 and Pandora; every family's log likelihood matches current main to numerical precision; every flag is identical; and time per call is no worse on CPU and A100. Check gradients too: these terms are differentiated.

Evidence: Science/development/cluster_solver_flags/results/SUMMARY.md (last section), `results/ral/speed/`, `scripts/speed/time_case.py`.
