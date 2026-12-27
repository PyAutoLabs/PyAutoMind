- completed: 2026-12-27
- library-pr: https://github.com/PyAutoLabs/PyAutoReduce/pull/165
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/669

Cloud Growth shift of 2026-12-27. Merged on the human's approval in chat ("Yes do it all prm I approve").

- **What changed:** optional `TargetSpec.final_ra` and `final_dec` centre the drizzled grid on a sky position (3c63e5e). Unset, the mosaics are byte-identical.
- **Checked with real drizzlepac 3.11.0** on synthetic WFC3/IR exposures: on the centre pixel to better than 1e-9 pixels.
- **Decision:** they also set the output size, because the two AstroDrizzle keywords alone put the position 0.68 and 1.39 pixels off centre and cut covered pixels.

## Original prompt

# PyAutoReduce: optional output grid centre (`final_ra` / `final_dec`)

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
Witness: a reduction with `final_ra`/`final_dec` set puts that sky position at the centre of the output grid to better than 0.01 px (checked through the output WCS) and records it in `reduction.json`; unset, the output is bit-identical to today.
Review-minutes: 9
Unattended: ready
Lane: any

Found by reduce_hst_f814w (wrap-up item 6), filed in phase 0 of the `data-reduction` epic.

Let a reduction centre the AstroDrizzle output grid on a chosen sky position (`final_ra`,
`final_dec`, e.g. the lens light), as the project hacked into `scripts/reduce_lens.py --grid-centre`.
Low priority: centring the 1430 core on a pixel changed its central chi-squared only 1.54 -> 1.33 and
moved no mass parameter (chain 421631). Record the grid centre in `reduction.json` when set.

Evidence: `Science/complete/reduce_hst_f814w/wiki/project/2026-12-12-wrap-up-lessons-for-pyautoreduce.md`
item 6, `2026-12-10-wave2-starred-diagnosis.md`, `scripts/reduce_lens.py`.

<!-- formalised by the Intake (Conception) Agent on 2026-12-12 from file:/tmp/claude-1000/-home-jammy-Code-PyAutoLabs/023a84ab-0df3-4ef6-8b1a-35839f47e92b/scratchpad/intake/a6.md -->
