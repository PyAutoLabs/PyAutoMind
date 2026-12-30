- completed: 2026-12-30
- library-pr: https://github.com/PyAutoLabs/PyAutoArray/pull/810
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/936
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1919
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/677
- pending-release: PyAutoArray@https://github.com/PyAutoLabs/PyAutoArray/pull/810
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/936
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1919

Cloud Growth shift of 2026-12-29. Merged on the human's command in chat ("Merge last night prs").

- **What changed:** The evidence of a regularized `Basis` with unregularized linear light and a pixelization has its regularization terms.
- **Note:** Old evidences of this model are wrong. These models get another identifier, so finished fits run again (human, 2026-12-30: "yes"). Finished sensitivity maps of it raise an error when rerun.

## Original prompt

# A regularized MGE next to an unregularized linear profile fails without a pixelization

Type: bug
Target: PyAutoArray
Repos:
- PyAutoArray
Themes:
- mge
- regularization
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: a fit of a `Basis` with a regularization and a linear light profile without one, and no pixelization, gives the same finite evidence on NumPy and JAX, which agrees with a calculation by hand.
Review-minutes: 5
Unattended: ready
Lane: any
Filed: 2026-12-29

Such a fit raises an `IndexError` on NumPy and a `TypeError` on JAX. `autoarray/inversion/inversion/abstract.py` (line 274) indexes with `mapper_indices`, which is an empty array of floats if there is no mapper.

Check a second point, which was only read in the code: near line 384, only the parameters of pixelizations are kept if any linear object has no regularization. The regularization terms of the MGE would then be missing from the evidence, without an error. If this is so, it matters more than the crash.

Source: cloud Growth shift of 2026-12-29.
