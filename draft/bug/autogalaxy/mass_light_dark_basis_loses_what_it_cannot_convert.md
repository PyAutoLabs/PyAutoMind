# The light-to-mass chaining helpers drop or refuse profiles they cannot convert

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: each profile class given to `mass_light_dark_from` and `mass_light_dark_basis_from` is either converted without loss or refused with a `ProfileException` that names it, and `linear_lp_to_standard=True` changes the result for a `Basis` as it does for a single profile.
Review-minutes: 5
Unattended: ready
Lane: any
Filed: 2026-12-31

Found while reviewing PyAutoGalaxy#939, and older than it:

- `mass_light_dark_from` ignores `linear_lp_to_standard` when the bulge is a `Basis`.
- `mass_light_dark_basis_from` turns a `GaussianMultipole` into a plain Gaussian, so its multipoles are lost without a warning.
- Other light classes, and models of some light and mass classes such as `lmp.Exponential`, end in a bare `AttributeError`.

#939 made operated profiles raise a `ProfileException`; the same treatment fits here. Do it after #939 is merged.

Source: cloud shift 2026-12-31-pm, reviews of PyAutoGalaxy#939.

**Built on 2027-01-01, not merged:** PyAutoGalaxy#943. What cannot be converted is refused; no new conversion is added. Do not start it again. Cloud shift 2027-01-01-pm.
