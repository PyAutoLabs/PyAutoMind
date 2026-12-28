- completed: 2026-12-28
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1904
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/671
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1904

Cloud Growth shift on EP of 2026-12-28. Merged on the human's command in chat ("Yes prm and wrap this all up"), as 36a850779.

- **What changed:** `TruncatedNormalMessage.kl` is the exact divergence, also far outside the limits, where it was wrong and then NaN. The separate `exact_kl` is gone.
- **Effect:** three runs that start far outside the limits stop after 6 updates instead of using all 90, with the same posterior. Ordinary runs stop at the same step.
- **Not reviewed** by a separate agent. The full `test_autofit` passes.

## Original prompt

# Stop EP runs with truncated priors on the exact KL divergence

Type: feature
Target: PyAutoFit
Repos:
- PyAutoFit
Themes:
- graphical-ep
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: `kl_tol` uses `TruncatedNormalMessage.exact_kl`; ordinary hierarchical runs take the same number of steps as before, and runs that start far outside the limits stop at the same posterior in fewer.
Review-minutes: 5
Unattended: ready
Lane: any
Blocked-by: PyAutoFit#1904
Filed: 2026-12-28

`TruncatedNormalMessage.kl` is a difference of normal CDFs. With the mean more than about 6 sigma below the lower limit it is wrong, then NaN or infinite, and `kl_tol` cannot stop the run. `exact_kl` does not have the fault. The new `residual_tol` already uses it, but the default `kl_tol` does not, as that changes when existing runs stop.

Tried with the switch made: 5 ordinary runs took the same number of steps. 5 runs with a start far in the tail took 5 to 10 steps instead of 60 to 120, with equal posteriors.

**The human decided yes on 2026-12-28 (PyAutoMind#671, question 1). Done in PyAutoFit#1904 (open): `kl` is the exact divergence and `exact_kl` is gone. Close this when #1904 is merged.**

Source: cloud Growth shift on EP of 2026-12-28 (PyAutoMind#671, PyAutoFit#1904).

<!-- formalised by the Intake (Conception) Agent on 2026-12-28 from file:/tmp/claude-0/s/199702507893/scratchpad/fu/c.md -->
