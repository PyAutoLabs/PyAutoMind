## Shipped

M200, r200 and the concentration of a gNFW now use its inner slope: PyAutoLabs/PyAutoGalaxy#867 (issue PyAutoLabs/PyAutoGalaxy#863).

- `AbstractgNFW.concentration` solved the NFW relation for every inner slope. `gNFW` now solves with its own enclosed mass, by bracketing. `inner_slope = 1` uses the NFW solver, so NFW values are bit-identical.
- The input mass of `gNFWVirialMassConcSph` is recovered to 1e-6 at slopes 0.2 to 1.9, and M200 equals a direct integral at slopes up to 2.4.
- PyAutoGalaxy suite, run serially, 3134 passed, 4 skipped; PyAutoLens 1351 passed, 1 xfailed, on a checkout two commits behind main; CI green.

Not covered: `cNFW` also uses the NFW relation and ignores its core. M200 is 0.1% too high for the default 0.01 arcsec core and 4.7% too high for a 0.5 arcsec core (`kappa_s = 0.06`, `scale_radius = 10`).

- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/867

## Original prompt

# M200, r200 and concentration of a gNFW ignore its inner slope

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Difficulty: small
Autonomy: supervised
Priority: high
Status: active
Witness: `mass_at_200_solar_masses` of `gNFWVirialMassConcSph(log10m_vir=13, overdens=200)` returns 1e13 to 1e-6 for inner slopes 0.5 to 1.9; NFW values are bit-identical.
Lane: any
Filed: 2026-12-16
Issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/863
Issued: 2026-12-16

Found while piloting slice 4 of `draft/feature/autogalaxy/stars_gnfw_lens_model_in_the_mass.md`, which reports M200 and needs this merged first.

`AbstractgNFW.concentration` solves the NFW relation for every inner slope, so `concentration`, `radius_at_200` and `mass_at_200_solar_masses` are wrong for a gNFW unless `inner_slope = 1`. For a halo of 1e13 solar masses (`gNFWVirialMassConcSph`, `c_2 = 6`, `overdens = 200`) the library returns 1.25e13 at slope 0.5, 1.00e13 at 1.0, 0.79e13 at 1.3, 0.49e13 at 1.6 and 0.04e13 at 1.9.

## Approved plan (human, 2026-12-16)

Use the gNFW enclosed mass in those three methods. NFW results stay the same. Tests recover the input mass of `gNFWVirialMassConcSph` at several slopes. Effective level: supervised; merge mode: human /prm. The human chose to merge PyAutoGalaxy#862 first (done).
