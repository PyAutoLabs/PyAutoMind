- completed: 2026-12-30
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/995
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/675
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/995

Cloud Growth shift of 2026-12-29. Merged on the human's command in chat ("Merge last night prs").

- **What changed:** Potential correction works with adapt sources and plots rectangular meshes.

## Original prompt

# Potential correction fits fail for adapt sources, linear light and rectangular plots

Type: bug
Target: PyAutoLens
Repos:
- PyAutoLens
Themes:
- potential-correction
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: a test for each of the four cases below fails on main and passes with the fix, or gives a clear error where the case is not supported.
Review-minutes: 8
Unattended: ready
Lane: any

Four failures on `main`. Each one raises an error; none gives a wrong result.

1. **`adapt_image` has no effect in `FitDpsiSrcImaging`,** so an `Adapt` or `AdaptSplit` source fails with `'NoneType' object has no attribute 'array'`. The image is passed under the name "source", which the unnamed galaxy never matches (`autolens/potential_correction/fit.py`, line 356 at 69ac474ec). `IterFitDpsiSrcImaging` has the same code, and the interferometer fits take no adapt image at all.
2. **A linear light profile** in the model fails.
3. **Plotting a rectangular source mesh** fails.
4. **The iterative fit with a `MaternKernel` lens mesh** stops with `ValueError: different number of values and points`.

Source: cloud Growth shift of 2026-12-27 (PyAutoMind#670).

<!-- formalised by the Intake (Conception) Agent on 2026-12-28 from file:/tmp/claude-0/s/430080212897/scratchpad/file2/dpsi_failures.md -->
