- completed: 2026-12-25
- workspace-pr: https://github.com/PyAutoLabs/autolens_workspace_developer/pull/152 (merged 4a58540431)
- approved: merged on the human's message in chat, "yes merge the Delaunay profiling PR and do the Mind close-out"; the repo has no CI, so no check ran on it
- summary: the Delaunay profiling scripts compute log det H as the library does: only the source-mesh block, without its constant mode. The PR reports that all six scripts pass, with new expected values attributed change by change.
- kNN-barycentric: expected value 26872.33 replaced by 26490.50 and the verdict changed from abandon to marginal, chosen by the human on 2026-12-22. 378 of the gap has no known cause.

## Original prompt

# jax_profiling delaunay scripts: step-by-step log evidence is -inf (log det H not grounded after #682)

Type: bug
Target: autolens_workspace_developer
Repos:
- autolens_workspace_developer
Difficulty: small
Autonomy: supervised
Priority: normal
Status: draft
Filed: 2026-12-21
Consequence: judge

## Finding

With the HST profiling dataset stamped for north-up (autolens_workspace_developer#150), `jax_profiling/jit/imaging/delaunay.py` loads but fails its correctness check: `log_evidence (inv matrices)` is `-inf` and `FitImaging.figure_of_merit` is 26297.519864 (shift 2026-12-21-pm, main + #150).

The script's own evidence formula takes `slogdet` of the regularization matrix. Since PyAutoArray#682 the library takes a pseudo-determinant: each block with a constant null mode is grounded and `log(P_b)` is added. `jit/imaging/pixelization.py` hit the same drift (9.21 in the evidence), and #150 fixed it by mirroring `inversion._intrinsic_regularization_blocks` in `compute_log_evidence`. Here the result is `-inf`, not an offset, which points to a singular H, not a jittered one. Confirm the cause before you copy that fix.

reproduce before fixing: `python jax_profiling/jit/imaging/delaunay.py` on main fails its inversion-matrix assertion with ACTUAL -inf.

## What to do

Mirror the library's log det H in the delaunay scripts (jit and, if it has one, gradient), then check whether its pins also moved, and attribute each move as #150 did.
