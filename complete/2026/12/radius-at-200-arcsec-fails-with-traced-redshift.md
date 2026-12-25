- completed: 2026-12-25
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/924 (merged 80903defd0)
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/924
- approved: merged on the human's message in chat, "yes prm on all"
- shift: cloud Growth run, https://github.com/PyAutoLabs/PyAutoMind/issues/665
- summary: the radius works with a traced redshift; `jit` and gradients match NumPy.
- witness: met.

## Original prompt

# radius_at_200_arcsec_from fails with a traced redshift

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Themes:
- jax-gradient
Difficulty: small
Autonomy: supervised
Priority: low
Status: formalised
Consequence: glance
Witness: jax.jit and jax.grad over redshift_object work with a float radius_at_200 and match NumPy; NumPy output is bit-identical.
Review-minutes: 3
Unattended: ready
Lane: any
Filed: 2026-12-24

`mcr_util.radius_at_200_arcsec_from` (`@PyAutoGalaxy/autogalaxy/profiles/mass/dark/mcr_util.py`) picks NumPy or JAX from `radius_at_200` alone. With a float radius and a traced `redshift_object` it raises `ConcretizationTypeError` (reproduced 2026-12-24).

Its two callers, in the truncated profiles, are not affected, because their radius is traced too. PyAutoGalaxy#919 fixed the sibling helpers with `xp_from`, which should fit here too.

Source: cloud Growth run, 2026-12-24 (12 bugs); filed at the human's request.
