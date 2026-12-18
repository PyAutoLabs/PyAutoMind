- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/891
Removed the dead `SersicGradient.decompose_convergence_via_mge`.

It called `self._decompose_convergence_via_mge`, which no class defines, so it always raised
`AttributeError`. Nothing calls it (PyAutoGalaxy, PyAutoLens, workspaces, HowTo, profiling repos and the
Euclid pipeline searched). The only `decompose_convergence_via_mge` in use is `MGEDecomposer`'s own. The
profile still decomposes through `cse_spec`, unchanged; declare-once slice 5 (MGE/CSE interface) can add
an `mge_spec` later if wanted.

Verification: reproduced the AttributeError on main; stellar + abstract mass tests 320 passed; targeted
smoke PASS; independent Opus review CLEAN. CI green. Merged unchanged by the human's /prm, 2026-12-18.

- issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/890
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/891

## Original prompt

# `mp.SersicGradient.decompose_convergence_via_mge` calls a method that does not exist

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Difficulty: small
Autonomy: supervised
Priority: low
Status: draft
Consequence: glance
Witness: either `SersicGradient.decompose_convergence_via_mge` is removed (no caller in PyAutoGalaxy, PyAutoLens or the workspaces), or it returns a decomposition that a unit test checks against `convergence_func` to a stated tolerance; it no longer raises `AttributeError`.
Review-minutes: 3
Unattended: ready
Verified: 2026-12-18 b191673a (PyAutoGalaxy)
Lane: any
Filed: 2026-11-30

Found by the declare-once refactor, slice 4 (PyAutoGalaxy#791 / PR #792), and left unchanged there because fixing it changes behaviour.

In `autogalaxy/profiles/mass/stellar/sersic_gradient.py`, `SersicGradient.decompose_convergence_via_mge(**kwargs)` builds a `sersic_gradient_2D(r)` function and returns `self._decompose_convergence_via_mge(func=..., radii_min=..., radii_max=...)`. No class in the package defines `_decompose_convergence_via_mge` (MGE lives in `mass/abstract/mge.py` as `MGEDecomposer`), so the method raises `AttributeError` when called. It looks like a leftover from before `MGEDecomposer`.

Decide by search first: if nothing calls it, delete it; otherwise route it through `MGEDecomposer`. Slice 5 of the declare-once epic (the MGE/CSE interface, ledger `draft/refactor/autogalaxy/pyautogalaxy_profiles_declare_each_profile_once.md` part C) changes how profiles declare their MGE decomposition, so coordinate with it: after slice 5 this becomes an `mge_spec` on `SersicGradient` or a deletion.
