# Read the RAL timings of the batched cluster deflections

Type: research
Target: PyAutoLens
Repos:
- PyAutoLens
- PyAutoGalaxy
Epic: cluster-usability
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: a table of old against new compile time, time per call, log likelihoods and flags for Pandora 7, MACS J0416 8 and MACS J0416 88 on the A100 and on 12 CPUs.
Review-minutes: 5
Unattended: never
Lane: ral
Filed: 2026-12-24

PyAutoGalaxy#907 and PyAutoLens#973 batch a cluster's same-type dPIE deflections. They merged on 2026-12-24 before their speed-up was read (record: `complete/2026/12/cluster-stacked-deflections.md`).

RAL jobs `425172` (A100) and `425175` (12 CPUs) were submitted on 2026-12-23 and run old and new code back to back. Each task fails if a log likelihood or a flag differs. Results: `Science/development/cluster_solver_flags/results/ral/stacked` (RAL or laptop, not a cloud session).

Check, against the task's "done when":
- compile time falls clearly in all three cases (before: 250-281 s on the A100 and 120-152 s on 12 CPUs for MACS J0416);
- time per call is no worse on either machine;
- log likelihoods and flags match.

Post the table on PyAutoLens#972. If compile time did not fall, or a call got slower, file that as its own prompt. The jobs ran the code of 2026-12-23 on frozen commits, not the merged `main`.
