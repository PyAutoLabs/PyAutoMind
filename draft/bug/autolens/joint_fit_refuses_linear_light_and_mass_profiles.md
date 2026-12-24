# Joint imaging fits refuse every linear light-and-mass profile

Type: bug
Target: PyAutoLens
Repos:
- PyAutoLens
Themes:
- multi-band
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: a joint fit of two datasets with an al.lmp_linear.Sersic lens passes joint_model_check and gives a finite likelihood, equal under NumPy and JAX.
Review-minutes: 5
Unattended: ready
Lane: any
Blocked-by: PyAutoLens#982
Filed: 2026-12-24

`joint_model_check` (`@PyAutoLens/autolens/imaging/model/joint/model_check.py`) raises for any joint model with an `al.lmp_linear.*` profile, even when the datasets are built with `base.copy()`:

> The lens model parameter galaxies.lens.mass.pytree_token differs between datasets 0 and 1: ... is 0 and ... is 2.

`pytree_token` is a counter which is unique to each object, not a model parameter. Reproduced 2026-12-24.

PyAutoLens#982 adds `BOOKKEEPING_NAMES`, the attributes the check skips. Adding `"pytree_token"` to it makes this model pass the check (tried). Whether the fit itself then works was not tried: check that too, and that each dataset solves its own intensity while the mass stays shared.

Source: cloud Growth run, 2026-12-24 (12 bugs); filed at the human's request.
