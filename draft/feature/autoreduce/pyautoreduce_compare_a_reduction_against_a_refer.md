# PyAutoReduce: compare a reduction against a reference dataset

Type: feature
Target: PyAutoReduce
Repos:
- PyAutoReduce
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Epic: data-reduction
Consequence: judge
Witness: on the three SLACS F814W reductions against their legacy datasets the check reproduces the project numbers: aperture flux ratios 0.993-1.004 after sky subtraction and the legacy frame as `rot90(k=3)` plus the measured integer roll.
Review-minutes: 9
Unattended: ready
Lane: wsl-data

Found by reduce_hst_f814w (wrap-up item 9, a QA check), filed in phase 0 of the `data-reduction`
epic. Needs no lens fit, so it belongs in PyAutoReduce (design rule R1).

A library check that compares a new reduction with a reference image of the same target (a legacy
reduction or any other): sky-subtracted aperture flux ratios (the F814W project found 0.993-1.004 in
every aperture after each image's own sky was subtracted); frame alignment, rotation **and** integer
roll (`frame_check.py` only sees flips; legacy SLACS cutouts are `rot90(k=3)` plus a 1-3 px roll);
radial-profile ratio; a blur-match kernel; the sub-pixel centre of the light. Output into
`reduction.json` when a reference is given.

Evidence: `Science/complete/reduce_hst_f814w/wiki/project/2026-12-12-wrap-up-lessons-for-pyautoreduce.md`
item 9, `2026-12-03-session1-default-reductions.md`, `results/tables/t4_*`,
`2026-12-12-pixel-scale-residuals-and-wave2-grids.md`.

<!-- formalised by the Intake (Conception) Agent on 2026-12-12 from file:/tmp/claude-1000/-home-jammy-Code-PyAutoLabs/023a84ab-0df3-4ef6-8b1a-35839f47e92b/scratchpad/intake/a9.md -->
