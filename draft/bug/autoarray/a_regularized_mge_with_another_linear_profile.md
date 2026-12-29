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
