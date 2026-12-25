- completed: 2026-12-25
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/924 (merged 80903defd0)
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/924
- approved: merged on the human's message in chat, "yes prm on all"
- shift: cloud Growth run, https://github.com/PyAutoLabs/PyAutoMind/issues/665
- summary: the potential at the default `ra=0` is the zero-core limit instead of NaN, and equals the line integral of the deflections.
- witness: met.

## Original prompt

# The dPIEMassB0 potential is NaN with its default core radius

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: glance
Witness: dPIEMassB0() with its default ra=0 gives a finite potential which equals the limit of small ra and the line integral of its deflections; values for ra > 0 are bit-identical.
Review-minutes: 4
Unattended: ready
Lane: any
Filed: 2026-12-24

`dPIEMassB0` has a default `ra=0.0`, and `potential_2d_from` returns NaN at every point for it. The deflections are finite. Reproduced 2026-12-24 with `ell_comps=(0.1, 0.05)`.

The formula in `_pi05` (`@PyAutoGalaxy/autogalaxy/profiles/mass/total/dual_pseudo_isothermal_mass.py`) divides by the core radius, although its limit at zero core is finite. PyAutoGalaxy#923 (merged 2026-12-24) changed the same function.

Source: cloud Growth run, 2026-12-24 (12 bugs); filed at the human's request.
