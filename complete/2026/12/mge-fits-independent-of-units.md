- completed: 2026-12-28
- library-pr: https://github.com/PyAutoLabs/PyAutoArray/pull/803
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/932 (tests, a docstring)
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/993 (tests)
- workspace-pr: https://github.com/PyAutoLabs/autolens_workspace_test/pull/410
- workspace-pr: https://github.com/PyAutoLabs/autolens_profiling/pull/601
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/670 (follow-up)
- pending-release: PyAutoArray@https://github.com/PyAutoLabs/PyAutoArray/pull/803
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/932
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/993

Merged on the human's command in chat, after they saw the size of the change.

- **What changed:** the value added to the curvature matrix diagonal of linear light is 1e-11 of its largest entry, not a fixed 1e-3, so an MGE fit does not depend on the units of its data. The config key is `no_regularization_add_to_curvature_diag_fraction`. A fixed value can still be given in Python.
- **Size of the change in log evidence:** 0 to 0.23 for good models with data around 1, 19 for a poor one, 25 to 137 for poor models if negative intensities are allowed. Data 10,000 times larger were wrong by 55,000 to 71,000. Six pinned scripts moved, five by 0.4 to 5 and one by 66.
- **Do not** compare MGE evidences across this change, or resume an unfinished MGE fit with the new code.
- **Also:** the JAX positive-only solve without a pixelization does not depend on the units either.
- **Left:** `draft/docs/autolens_workspace/workspace_configs_have_an_mge_setting_which.md` and `draft/bug/autolens_profiling/the_hazard_scan_of_autolens_profiling_stops.md`.

## Original prompt

# MGE fits are wrong for data in counts

Type: bug
Target: PyAutoArray
Repos:
- PyAutoArray
- PyAutoGalaxy
- PyAutoLens
Themes:
- mge
- inversion
Difficulty: medium
Autonomy: supervised
Priority: high
Memory: wiki/methods/concepts/autodiff-implicit-diff.md
Status: formalised
Consequence: judge
Witness: the chi-squared of an MGE fit does not change if the data and noise map are both multiplied by 1e4 (it goes from 2067 to 143954 now), on NumPy and JAX.
Review-minutes: 10
Unattended: ready
Lane: any

Linear light profiles without a regularization, such as an ordinary MGE, get a fixed value on the diagonal of the curvature matrix: `inversion.no_regularization_add_to_curvature_diag_value`, 1e-3 in the packaged configuration. The curvature matrix scales as 1 / noise squared, so for data with large values (counts, not electrons per second) the 1e-3 is larger than the data's own terms. It then pulls the intensities towards zero, and the fit is badly wrong **without any error**.

## Reproduction

One simulated lens: 30 linear Gaussians for the lens and a linear `SersicCore` source, 2128 data pixels, positive-only solver. Data and noise map are multiplied by the same number, which should not change the chi-squared. NumPy and JAX agree to every digit shown, and the result at 1e4 is the same on `main`.

| Multiplied by | Median noise | Chi-squared, 1e-3 (default) | Chi-squared, 1e-8 |
|---|---|---|---|
| 1 | 0.03 | 2066.7 | 2066.6 |
| 100 | 3.0 | 2608.0 | 2066.6 |
| 1000 | 30 | 26649.5 | 2067.1 |
| 10000 | 296 | 143953.9 | 2119.1 |

- With values of order 1 the default costs little: 0.08 in the evidence with the positive-only solver, 4 to 5 with the free one.
- A smaller fixed value only moves the problem: 1e-8 is wrong at 10000 too.
- **Zero is not safe:** the fit then raised an `InversionException` with a linear source and the positive-only solver.

## To decide and do

- Make the value relative to the curvature matrix, for example a small fraction of its largest or own diagonal entry, so that a fit does not depend on the units. Find the smallest fraction that keeps the solve stable for 30 to 120 Gaussians, single precision, both solvers, NumPy and JAX.
- This changes every MGE fit, slightly for data of order 1. The human should see the size of the change on real fits before it is merged.
- Until then, a warning for a dataset whose curvature terms are comparable to the value would stop silent errors.
- The setting can be changed by hand in `general.yaml` or `Settings`. The value is also used in `imaging_numba/sparse.py` and `joint/group.py`.

Found on 28 December 2026 while checking the human's remark that the small values are mainly there for the Gaussians of an MGE (PyAutoMind#670).

<!-- formalised by the Intake (Conception) Agent on 2026-12-28 from file:/tmp/claude-0/s/430080212897/scratchpad/file/mge_diag.md -->
