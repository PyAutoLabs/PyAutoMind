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
