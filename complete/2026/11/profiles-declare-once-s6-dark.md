## profiles-declare-once-s6-dark
- issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/796
- completed: 2026-11-30
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/797
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/797
- epic: pyautogalaxy-profiles-declare-each-profile-once (slice 6 of 8)
- summary: `mcr_util.lensing_units_from(redshift_object, redshift_source, cosmology=None, xp=np)` returns the critical density, critical surface density and kpc per arcsec, and replaces the hand-written trio in mcr_util (Duffy, ludlow16_cosmology), the three virial-mass conversions and nfw_truncated (two methods). `GeometryProfile.__init_subclass__(native_from=...)` (`_derive.parameterised_init_from`): a pure function converts physical parameters to the shape's native ones. The signature is the shape's centre (and ell_comps) plus the function's parameters; the constructor stores the parameters the shape does not take, in declared order, then calls the shape. D3 (human): the eight uniform classes (NFWMCRDuffySph, NFWMCRLudlow, NFWMCRScatterLudlow(Sph), cNFWMCRScatterLudlow(Sph), gNFWMCRLudlow, NFWTruncatedMCRScatterLudlowSph) declare one; NFWTruncatedMCRDuffySph, the virial-mass classes, Kaplinghat and Yang keep their constructors. Merged as 69da7745.
- witness: identity golden unchanged; main-vs-branch sweep of 21 dark classes (defaults and swept parameters): identical repr and `__dict__` keys, order, types and values, cosmology outputs and bit-identical lensing quantities on NumPy and JAX; numeric compare 0; full suite 2537 passed; PyAutoLens 1161 passed; CI green.
- traps: `GeometryProfile.__repr__` prints `__dict__` in insertion order and `__eq__` compares `__dict__`, so a generated constructor must reproduce the order of attribute assignment. Pickled bytes of an equal `__dict__` can differ by memo back-references to shared default objects; compare unpickled contents. A parameterised class cannot gain a base class (it would change the MRO and so the priors and identifiers), hence a class keyword.

## Original prompt

# Profiles declare-once, slice 6: dark-matter parameterisations and the lensing-units helper

Type: refactor
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Difficulty: medium
Autonomy: supervised
Priority: high
Status: formalised
Consequence: judge
Epic: pyautogalaxy-profiles-declare-each-profile-once
Phase: 6
Witness: `test_autogalaxy/profiles/test_profile_identity.py` passes with the golden file untouched; for every dark-matter class, a main-vs-branch comparison of default and swept instances gives an identical `__dict__` (keys, insertion order and values, so `__repr__` and `__eq__` are unchanged) and bit-identical deflections, convergence and potential on NumPy and JAX; `numeric_snapshot.py compare` reports 0; the full PyAutoGalaxy suite and the PyAutoLens unit tests pass against the branch.
Review-minutes: 12
Lane: any
Filed: 2026-11-30
Issued: 2026-11-30
Issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/796

Slice 6 of the epic ledger `draft/refactor/autogalaxy/pyautogalaxy_profiles_declare_each_profile_once.md`, part D. It is the pattern the stars epic's new dark-matter parameterisations use (`draft/feature/autogalaxy/stars_gnfw_lens_model_in_the_mass_s1_building_blocks.md`, `..._s3_physical_units_profiles.md`: the gNFW by aperture mass and by M200).

## What is there now (PyAutoGalaxy c5c862b3)

- **The lensing units for a pair of redshifts.** Planck15's critical density, critical surface density between the redshifts and kpc per arcsec are computed in:
  - `mcr_util.py` (`kappa_s_and_scale_radius_for_duffy`, `radius_at_200_arcsec_from`, and `ludlow16_cosmology`, which serves three Ludlow functions, `kaplinghat_mcr.py` and `yang24_mcr.py`);
  - `nfw_virial_mass_conc.py`, `gnfw_virial_mass_conc.py`, `gnfw_virial_mass_gnfw_conc.py`;
  - `nfw_truncated.py` (two methods);
  - the mass and concentration output methods of `dark/abstract.py`, which take an optional cosmology.
- **The parameterised classes.**
  - Eight follow one pattern: store their own inputs, convert with one function to native `(kappa_s, scale_radius[, core_radius])`, and call the shape. These are NFWMCRDuffySph, NFWMCRLudlow, NFWMCRScatterLudlow(Sph), cNFWMCRScatterLudlow(Sph), gNFWMCRLudlow and NFWTruncatedMCRScatterLudlowSph. The four scatter-free classes are already derived from them (slice 3).
  - The others do not follow it:
    - NFWTruncatedMCRDuffySph stores only `mass_at_200` (ledger "found on the way" item 4);
    - NFWVirialMassConcSph stores three of its five inputs;
    - the gNFW virial classes store derived `virial_radius` and `overdens` after the shape call;
    - Kaplinghat and Yang compute evolved SIDM quantities in their constructors.
- `GeometryProfile.__repr__` prints `__dict__` in insertion order and `__eq__` compares `__dict__`, so a shared constructor must keep each class's attributes and their order.

## Plan

1. **The units helper.** Add `lensing_units_from(redshift_object, redshift_source, cosmology=None, xp=np)` in `mass/dark/mcr_util.py`, or a small `mass/dark/units.py`. It returns the critical density, the critical surface density (solar masses per kpc²) and kpc per arcsec, with today's calls and `xp` handling. Every site above uses it, and `ludlow16_cosmology` becomes a thin wrapper. Tell the cosmology-module task about it.
2. **The parameterisation pattern** (scope: decision D3). A parameterised class declares its shape, its own parameters and one pure function, `native_from(**parameters) -> dict`. A shared constructor stores the inputs in declaration order, calls the function and calls the shape.

## Decision (ruled by the human, 2026-11-30)

D3. Scope of the parameterisation pattern:
**Ruled: (a).**
- **(a) the eight uniform classes**, plus the units helper everywhere. The irregular ones keep their constructors, using the helper, and are documented as exceptions.
- **(b) all parameterised classes**, with per-class options for stored attributes, their order and extra derived attributes.
- **(c) the units helper only.** Define the pattern later, with the stars epic's new gNFW parameterisations as its first users.

## Not in this slice

The cosmology module itself; the new stars profiles; the "found on the way" items (kept as they are); anything that changes a name, a signature, a stored attribute, a prior, an identifier or a computed value.
