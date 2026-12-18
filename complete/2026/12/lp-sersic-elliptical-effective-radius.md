- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/889
`lp.Sersic.elliptical_effective_radius` no longer raises `NameError`.

`AbstractSersic.elliptical_effective_radius` (light profiles) referenced an undefined `xp`. It is now
NumPy-side, identical to the stellar-mass Sersic: `self.effective_radius / np.sqrt(self.axis_ratio())`.
Every light Sersic variant inherits the fix (standard, linear, operated, cored, multipole,
Exponential/DevVaucouleurs, lmp).

Verification: light + stellar profile modules 352 passed; witness PASS (1.2553940859557158 = 1/sqrt(q),
equal to mp.Sersic); targeted smoke PASS; independent Opus review CLEAN. CI green. Merged unchanged by
the human's /prm, 2026-12-18.

- issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/888
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/889

## Original prompt

# `lp.Sersic().elliptical_effective_radius` raises NameError (`xp` undefined)

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Difficulty: small
Autonomy: supervised
Priority: low
Status: draft
Consequence: glance
Witness: `ag.lp.Sersic(ell_comps=(0.2, 0.1), effective_radius=1.0).elliptical_effective_radius` returns `effective_radius / sqrt(axis_ratio)` (matching `ag.mp.Sersic`'s property for the same parameters) instead of raising `NameError`, with a unit test covering an elliptical and a spherical light Sersic; the rest of the suite passes.
Review-minutes: 3
Unattended: ready
Verified: 2026-12-18 b191673a (PyAutoGalaxy)
Lane: any
Filed: 2026-11-30

Found by the declare-once refactor, slice 4 (PyAutoGalaxy#791 / PR #792), and left unchanged there because fixing it changes behaviour.

In `autogalaxy/profiles/light/standard/sersic.py`, the property `AbstractSersic.elliptical_effective_radius` returns `self.effective_radius / xp.sqrt(self.axis_ratio(xp))`. `xp` is not defined in that scope (the module imports `numpy as np`; a property takes no `xp` argument), so any access raises `NameError: name 'xp' is not defined`. Every light Sersic inherits it (`lp.Sersic`, `lp.Exponential`, `lp.DevVaucouleurs`, the cored and multipole Sersics, and the linear/operated variants).

The stellar mass counterpart (`autogalaxy/profiles/mass/stellar/sersic.py`, `AbstractSersic.elliptical_effective_radius`) works. Use `np` (a property is NumPy-side) or mirror the mass implementation. Check that nothing relies on the property being broken: search PyAutoLens and the workspaces for `elliptical_effective_radius`.
