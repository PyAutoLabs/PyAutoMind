- completed: 2027-01-02
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/943
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/943

Built by cloud shift 2027-01-01-pm, no issue. Reviewed by a separate agent. Merged on the human's command ("Yes to all fix and prm").

The fault described below is fixed, with a test.

## Original prompt

# NumPy fit of a multi-Gaussian expansion fails when its parameters are JAX arrays

Type: bug
Target: autogalaxy
Repos:
- PyAutoGalaxy
Difficulty: small
Autonomy: supervised
Priority: normal
Status: draft
Consequence: judge
Witness: A test builds linear Gaussians which share JAX-array centre and ell_comps, evaluates them with xp=np, and gets the values of the same model with floats.
Review-minutes: 8
Unattended: ready
Lane: any
Filed: 2026-12-31

Found by the Homeostasis shift 2026-12-31-pm2.

`autogalaxy/profiles/light/linear/abstract.py`, about line 437: profiles are grouped by a dictionary key made of `centre` and `ell_comps`. The key uses `id(value)` for JAX values only when `self._xp is not np`. A NumPy fit of an instance whose parameters are JAX arrays puts the arrays themselves into the key and raises `TypeError: unhashable type: 'ArrayImpl'`. Seen in `autolens_workspace_developer`; the code was read, the case was not reduced yet.

Convert concrete array values to floats for the key (or fall back to `id`), and keep the grouping of the traced path as it is.
