- completed: 2026-12-28
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/991
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/670
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/991

Cloud Growth shift of 2026-12-27. Merged on the human's command in chat ("Prm all").

- **What changed:** the potential correction evidence uses the pseudo-determinant of the regularization matrix, as `FitImaging` does.
- **Effect:** log evidences with a `Constant` or `Adapt` type source rise by a constant 9.21, so do not compare them with earlier ones. At very small coefficients the old values were wrong by far more (258 in one test at 1e-6).
- **Also:** two pixelizations that both leave the source level free, in one fit, now stop the search with a clear error.
- **Checked:** high-precision arithmetic agrees to 3e-9. `subhalo_recovery_evidence.py` was run only for its one-shot half.

## Original prompt

# Potential correction should use the pseudo-determinant

Type: bug
Target: PyAutoLens
Repos:
- PyAutoLens
Themes:
- potential-correction
- regularization
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Filed: 2026-12-27
Consequence: judge
Witness: the potential correction evidence with a `Constant` and an `Adapt` source matches high-precision arithmetic to 0.01 for coefficients from 1e-6 to 1e3; at 1 and above it changes by at most a constant.
Review-minutes: 10
Unattended: ready
Lane: any

`autolens/potential_correction/dense_util.py` takes ordinary determinants of the regularization matrices (`slogdet` and `cholesky`, about lines 138 and 211). The matrices of `Constant`, `Adapt` and similar schemes are singular, so PyAutoLens#990 adds the old 1e-8 to their diagonal for potential correction only.

That keeps the old values, including the old error: at small coefficients the 1e-8 dominates and the evidence is too high. The size of that error here is not measured; it follows from the same fault in ordinary fits, where it was 7 to 26 at a coefficient of 1e-4.

Ordinary fits use the pseudo-determinant (PyAutoArray `autoarray/inversion/inversion/constant_mode.py`). Use it here too, then remove the helper of PyAutoLens#990. The potential corrections `dpsi` have their own regularization, so check which null modes that has.

Source: follow-up of the cloud Growth shift of 2026-12-27 (PyAutoMind#669).

<!-- formalised by the Intake (Conception) Agent on 2026-12-27 from file:/tmp/claude-0/s/169261710173/scratchpad/file/potential_correction_should_use_the_pseudo_determinant.md -->
