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
