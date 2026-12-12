# PyAutoReduce: run the detector-angle weight test for WFC3/IR as well as ACS

Type: feature
Target: PyAutoReduce
Repos:
- PyAutoReduce
Difficulty: small
Autonomy: supervised
Priority: low
Status: formalised
Epic: data-reduction
Consequence: judge
Witness: the detector-angle weight test runs on a WFC3/IR reduction and writes its line ratios into `reduction.json`; on the three SLACS F160W reductions it raises no flag (minimum line ratio 0.915-0.955, as measured by hand).
Review-minutes: 9
Unattended: ready
Lane: wsl-data

Found by reduce_hst_f160w (handoff item F6), filed in phase 0 of the `data-reduction` epic; the
phase 6 prompt lists it under "Related, not members".

The detector-angle weight-stripe test added for `local_weight_deficit` (PyAutoReduce#91/#92) runs for
ACS only. Run by hand on the three F160W reductions it finds nothing (minimum line ratio
0.915-0.955), so enabling it for WFC3/IR is cheap and makes the QA the same across HST instruments.
with no new flags on the three SLACS F160W reductions.

Evidence: `Science/development/reduce_hst_f160w/wiki/project/2026-12-08-wave1-build.md`;
handoff row F6.

<!-- formalised by the Intake (Conception) Agent on 2026-12-12 from file:/tmp/claude-1000/-home-jammy-Code-PyAutoLabs/023a84ab-0df3-4ef6-8b1a-35839f47e92b/scratchpad/intake/f6.md -->
