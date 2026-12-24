# dPIEPotential's potential fails under JAX

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: glance
Witness: dPIEPotential.potential_2d_from(xp=jnp) matches NumPy to 1e-10 relative, and its ell_comps gradient matches finite differences; NumPy output is bit-identical.
Review-minutes: 3
Unattended: ready
Lane: any
Filed: 2026-12-24

`ag.mp.dPIEPotential(...).potential_2d_from(grid, xp=jnp)` raises `TypeError`; the NumPy path works (reproduced 2026-12-24 with `ell_comps=(0.1, 0.05)`).

Its `convergence_func` is given a wrapped `ArrayIrregular` by the MGE decomposition (`@PyAutoGalaxy/autogalaxy/profiles/mass/abstract/mge.py`, near line 543) and passes it to `jnp.sqrt`.

Once it runs, also check its `ell_comps` gradient at and near (0, 0). That could not be measured while it fails.

Source: cloud Growth run, 2026-12-24 (12 bugs); filed at the human's request.
