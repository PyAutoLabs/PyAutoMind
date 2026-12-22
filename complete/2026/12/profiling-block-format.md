# Read PyAutoArray's new regularization block format

Merged [autolens_profiling #573](https://github.com/PyAutoLabs/autolens_profiling/pull/573) at 1d4b27d5a on 2026-12-22, closing [autolens_profiling #571](https://github.com/PyAutoLabs/autolens_profiling/issues/571). The human approved fix, review and merge in chat ("Fix and merge").

PyAutoArray#770 changed an internal format and moved pinned lines, so about 45 tests failed and every autolens_profiling PR went red. Both formats are now read, the lines are re-pinned, and the new constant-mode code has its own timing label, `constant_mode_solve`. The independent review found nothing blocking; its two documentation notes were added.

Know before using it:
- `log_det_curvature_reg` timings from before and after PyAutoArray#770 are not comparable. With no edge zeroing the Cholesky moved to `constant_mode_solve`.
- The experimental `schur_*` log-determinant options were silently wrong by up to 36 in log-evidence with the new PyAutoArray. They now hand over to the library, so their submit script needs an older PyAutoArray.
- Not run: a GPU trace.

## Original prompt

# Read PyAutoArray's new regularization block format

Type: bug
Target: autolens_profiling
Repos:
- autolens_profiling
Autonomy: supervised
Consequence: judge
Unattended: never
Difficulty: small
Issue: https://github.com/PyAutoLabs/autolens_profiling/issues/571
Issued: 2026-12-22
Witness: `pytest scripts/misc/likelihood_breakdown/test` passes against PyAutoArray main

PyAutoArray#770 changed `_intrinsic_regularization_blocks` and moved the lines `xla_attribution.py` pins, so about 45 tests fail and every autolens_profiling PR goes red. Read both formats, re-pin the lines, and label the new constant-mode code correctly. No result changes.

Human, 2026-12-22, asked whether to fix, review and merge this once green: "Fix and merge".
