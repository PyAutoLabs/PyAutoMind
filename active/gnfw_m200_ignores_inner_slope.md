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
