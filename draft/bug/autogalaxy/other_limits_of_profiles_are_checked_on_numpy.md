# Limits on the Sersic index, scale radius and redshift are checked on NumPy only

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Themes:
- jax
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: for 2,000 draws from priors which reach invalid values, JAX rejects the same draws as NumPy for each limit in `profiles/validate.py`; models which declare nothing compile to the same jaxpr.
Review-minutes: 4
Unattended: ready
Lane: any
Filed: 2026-12-29

Since the shift of 2026-12-29, a class can declare `__model_valid__`, and JAX fits reject elliptical components with a magnitude of 1 or more as NumPy fits do. The other limits in `autogalaxy/profiles/validate.py` (Sersic index, scale radius, redshifts) are still checked on NumPy only.

This was read in the code, not run. Reproduce it first. Say on the PR which JAX fits change.

Source: cloud Growth shift of 2026-12-29.
