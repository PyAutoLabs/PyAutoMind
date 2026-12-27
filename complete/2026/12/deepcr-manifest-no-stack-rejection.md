- completed: 2026-12-27
- library-pr: https://github.com/PyAutoLabs/PyAutoReduce/pull/165
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/669

Cloud Growth shift of 2026-12-27. Merged on the human's approval in chat ("Yes do it all prm I approve").

- **What changed:** deepCR reductions no longer record that stack rejection ran (9bd9966). No pixels change.
- **Not tested on a real reduction.**

## Original prompt

# The frame manifest says stack rejection ran for a deepCR reduction

Type: bug
Target: PyAutoReduce
Repos:
- PyAutoReduce
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: an ACS reduction of several exposures with `cr_method="deepcr"` writes `driz_cr_run: false` and a source note naming deepCR; `driz_cr` and `none` reductions are unchanged.
Review-minutes: 5
Unattended: ready
Lane: any
Filed: 2026-12-26

`_package_frames` in `autoreduce/pipeline.py:1095` sets `driz_cr_run` to true for any `cr_method` except `none`. With `deepcr`, `drizzle_kwargs_for` switches `driz_cr` off, so no stack rejection runs. `frames/manifest.json` then records `driz_cr_run: true`, and the source note calls the exposures "driz_cr-flagged".

Reproduced on `main` (3d6347173) through `reduce_target` with the stages stubbed: the frame writer was given `driz_cr_run=True`, while the AstroDrizzle keyword was `driz_cr=False`. No real reduction was run. The flag is only recorded, so pixels should not change.

**Do not only flip the flag.** The text used when it is false says the DQ "carries no driz_cr cosmic-ray flags; the per-frame CR mask is the only cosmic-ray rejection" (`autoreduce/package/frames.py:790`). The deepCR route writes its masks into the same DQ bit, 4096, so it needs its own wording there and in the description of that bit.

Related: `_StageContext.__post_init__` (`pipeline.py:83`) does not resolve an unset `cr_method`, so a WFC3/IR context built directly gets the same false record. `reduce_target` resolves it first and is not affected. The only direct use found is `scripts/star_tests_control.py`.

Source: cloud Remodelling shift, 2026-12-26, left out when its bugs were filed; filed at the human's request after a review of the shift.
