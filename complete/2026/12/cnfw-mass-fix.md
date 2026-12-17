## cnfw-mass-fix
- issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/881
- completed: 2026-12-17
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/882
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/882
- summary: `cNFWMCRLudlow(Sph)` and `cNFWMCRScatterLudlow(Sph)` enclose the `mass_at_200` they are given. They were too massive (7% at f_c 0.01, over 2x at 0.1, about 1e10 above about 0.2, where a clamp applied) because the mass integral divided by (1 + f_c)^2 instead of (1 - f_c)^2. The M200, r200 and concentration read back from any cored NFW account for its core.
- witness: passed. The mass from a numerical integral of the density equals `mass_at_200` to 1e-6 for f_c from 1e-4 to 1 in six cored classes, on NumPy and JAX, and `mass_at_200_solar_masses` returns it. In 162 cases of the relation and virial-mass classes only `kappa_s` of the four cored classes changed.
- results change: refit any model which used the four classes (releases up to and including 2026.12.17.1). Identifiers do not change, so restart an unfinished fit. No science project was found to use them (scripts and notes searched, not output folders).
- gotchas: the old tests compared each class with a cNFW built from its own `kappa_s`, so they could not see the error; test a mass against an integral of the density.

## Original prompt

# Cored NFW halos enclose more than their M200

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Autonomy: supervised
Priority: high
Status: active
Witness: unit tests show the four cNFWMCR classes enclose mass_at_200 inside r200 to 1e-6 for f_c from 1e-4 to 0.5, on NumPy and JAX, and that mass_at_200_solar_masses returns it.
Filed: 2026-12-17
Issued: 2026-12-17

Found while adding `cNFWM200` (PyAutoGalaxy#876, slice 3 of stars-gnfw-lens-model-in-the-mass).

## Bug 1: the mass-concentration classes are too massive

`cNFWMCRLudlow(Sph)` and `cNFWMCRScatterLudlow(Sph)` enclose more than their `mass_at_200` inside r200.
`mcr_util.kappa_s_scale_radius_and_core_radius_for_ludlow` divides the first term of the mass integral
by `(1 + f_c)^2`. Integrating x^2 / ((x + f_c)(1 + x)^2) from 0 to c gives `(1 - f_c)^2`.

Enclosed mass / `mass_at_200` (halo at redshift 0.5, source at 1.0):

| `f_c` | 0.01 | 0.05 | 0.1 | 0.15 | 0.2 and above |
|---|---|---|---|---|---|
| 1e9 Msun | 1.07 | 1.41 | 2.21 | 4.42 | 50 at 0.2, 1e10 at 0.3 |
| 1e13 Msun | 1.08 | 1.51 | 2.79 | 12.2 | 1e10 |

The wrong factor becomes negative at large `f_c`, where a clamp to 1e-10 makes the halo about 1e10 times
too massive. The default prior on `f_c` goes to 0.5, so it covers this range. The correct integral is
always positive.

## Bug 2: M200 and concentration read from a cored halo are too high

`cNFW.mass_at_200_solar_masses`, `radius_at_200` and `concentration` solve the NFW relation, which
ignores the core. At c = 6 the M200 is 1.01 times the true value at `f_c` 0.01, 1.09 at 0.1 and 1.37 at 0.5.

## Why the tests missed both

The existing tests compare each class with a `cNFW` built from its own `kappa_s`.

## Who is affected

No science project, workspace script that fits a lens, or Cortex ledger uses the classes. One guide plots
one: `scripts/guides/profiles/light_and_mass_profiles.py` in autolens_workspace.
