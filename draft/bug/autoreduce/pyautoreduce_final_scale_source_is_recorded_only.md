# PyAutoReduce: `final_scale_source` is recorded only by `reduce_target`

Type: bug
Target: PyAutoReduce
Repos:
- PyAutoReduce
Difficulty: small
Autonomy: supervised
Priority: low
Status: formalised
Epic: data-reduction
Consequence: judge
Witness: a stage-by-stage drive (acquire, align, drizzle, package called in turn) writes a non-null `final_scale_source` into `reduction.json`, equal to what `reduce_target` writes for the same `TargetSpec`; a unit test covers both routes.
Review-minutes: 9
Unattended: ready
Lane: any

Found by reduce_hst_f160w (handoff item B5, minor), filed in phase 0 of the `data-reduction` epic.

`reduction.json`'s `final_scale_source` is written only by `reduce_target`, so drivers that run the
stages one by one (acquire, align, drizzle, package) record `None`. Write it wherever the drizzle
stage resolves `final_scale`, so every route records where the output scale came from (explicit
`TargetSpec.final_scale` or the instrument adapter's recommended scale, PyAutoReduce#100/#101).

Evidence: `Science/development/reduce_hst_f160w/wiki/project/2026-12-08-wave1-build.md`;
handoff `wiki/project/handoff_pyautoreduce.md` row B5. Phase 5 of the epic (the per-dataset record)
owns `reduction.json`'s shape; this is a one-field fix that can land before it.

<!-- formalised by the Intake (Conception) Agent on 2026-12-12 from file:/tmp/claude-1000/-home-jammy-Code-PyAutoLabs/023a84ab-0df3-4ef6-8b1a-35839f47e92b/scratchpad/intake/b5.md -->
