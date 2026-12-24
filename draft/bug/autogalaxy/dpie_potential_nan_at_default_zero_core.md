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
Blocked-by: PyAutoGalaxy#923
Filed: 2026-12-24

`dPIEMassB0` has a default `ra=0.0`, and `potential_2d_from` returns NaN at every point for it. The deflections are finite. Reproduced 2026-12-24 with `ell_comps=(0.1, 0.05)`.

The formula in `_pi05` (`@PyAutoGalaxy/autogalaxy/profiles/mass/total/dual_pseudo_isothermal_mass.py`) divides by the core radius, although its limit at zero core is finite. Start from the branch with the dPIE potential gradient fix (PyAutoGalaxy#923) or wait for it to merge, because it changes the same function.

Source: cloud Growth run, 2026-12-24 (12 bugs); filed at the human's request.
