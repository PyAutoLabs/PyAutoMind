- completed: 2026-12-30
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/936
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1919
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/677
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/936
- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1919

Cloud Growth shift of 2026-12-29. Merged on the human's command in chat ("Merge last night prs").

- **What changed:** JAX fits reject the scale radii, Sersic indexes, redshifts and multipoles which NumPy fits refuse.
- **Note:** JAX fits whose priors reach such a value give other results.

## Original prompt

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
