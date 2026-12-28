- completed: 2026-12-28
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/670

Cloud Growth shift of 2026-12-27. Research only.

- **Report:** https://github.com/PyAutoLabs/PyAutoMind/issues/670#issuecomment-8133429986. No library was changed.
- **Recommendation:** leave the prior limits alone and take the fixed 1e-8 out of `ConstantZeroth`. The human agreed, if its use with an MGE is tested: `draft/bug/autoarray/remove_the_fixed_1e_8_from_constantzeroth.md`.
- **Why the limits can stay:** where `Adapt` and `Constant` fail, the evidence is 1200 to 7000 below the best. No finite evidence there was more than 2.4 too high.
- **Found on the way:** a failed NumPy fit ends a PyAutoGalaxy search, because its analyses do not turn a `LinAlgError` into a resample.

## Original prompt

# Pixelized fits that fail at the smallest coefficients

Type: research
Target: PyAutoArray
Repos:
- PyAutoArray
Themes:
- pixelization
- regularization
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Filed: 2026-12-27
Consequence: judge
Witness: a table of failure rate and evidence error against coefficient for each case below, and one recommendation (change the prior limits, change the calculation, or leave it) with its effect on evidences.
Review-minutes: 10
Unattended: ready
Lane: any

PyAutoArray#797 fixed two-source evidences, but some fits still fail at the smallest coefficients. A search rejects a point that raises, so the question is whether these regions matter to real fits, and if so whether to raise the prior limits.

- **`Adapt`, one or more sources:** can raise `LinAlgError` at about 1e-4 and below, if the data do not determine every source pixel that they reach, or if two sources have the same source-plane grid. Changing one Einstein radius from 0.500 to 0.501 removed the second case.
- **Two `Zeroth` sources:** with `AdaptSplitZerothPower` and both zeroth coefficients at 1e-6, the lower prior limit, 4 of 6 fits failed. None did at 3e-6, but evidences there still had errors of a few tenths.
- **`ConstantZeroth`:** still adds a fixed 1e-8. With both coefficients at 1e-6 its evidence is too high by 1986, and by 13.8 with a neighbour coefficient of 1 and a zeroth coefficient of 1e-6.
- **One `Constant` source:** 12 of 768 fits failed at 1e-6 with very high signal-to-noise, all on `RectangularUniform`.

**Already tried, do not repeat:** holding the level of `Zeroth` sources with `has_exact_row_sums` shifts good evidences by an amount that depends on the coefficient (-6.9 at 1e-6, -0.4 at 1e-3), so it would bias a fit.

`active/investigate_why_adapt_and_adaptsplit_give_failed.md` (PyAutoArray#766) covers failures and false peaks at large coefficients. Its numbers predate PyAutoArray#797.

Source: follow-up of the cloud Growth shift of 2026-12-27 (PyAutoMind#669).

<!-- formalised by the Intake (Conception) Agent on 2026-12-27 from file:/tmp/claude-0/s/169261710173/scratchpad/file/pixelized_fits_that_fail_at_the_smallest_coefficients.md -->
