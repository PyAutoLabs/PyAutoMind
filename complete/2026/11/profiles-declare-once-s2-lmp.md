## profiles-declare-once-s2-lmp
- issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/787
- completed: 2026-11-29
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/788
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/788
- epic: pyautogalaxy-profiles-declare-each-profile-once (slice 2 of 8)
- summary: `light_and_mass_profiles.py` and `light_linear_and_mass_profiles.py` are now one declaration per class (1407 → 280 lines). The classes that call both a light and a mass constructor declare `init_from=(light, mass), signature_from=mass`; the Sph, Exponential and DevVaucouleurs classes declare `fixed=`. Every class keeps its bases, including the repeated `LightMassProfile`. `lmp.Chameleon` keeps `core_radius_1=0.005` via `defaults=`. `lmp_mapping_dict` is replaced by a same-name lookup in `light_and_mass_profiles`. The documentation test now covers lp, lp_linear, lp_snr, mp, lmp and lmp_linear. Merged as 6779e480.
- witness: identity golden unchanged; numeric compare 0 on NumPy and JAX (baseline on 8ec186e5); test_derive 74 passed; full suite 2487 passed; PyAutoLens 1161 passed against the branch; CI 3.12, 3.13, nojax and docs-build green.
- traps: the derivation record cannot name the standard counterpart of an `lmp_linear` class (neither parent is the `lmp` class), hence the same-name rule. Only lmp.Chameleon's default differed from its mass parent across all 30 signatures; this was checked programmatically before converting.

## Original prompt

# Profiles declare-once, slice 2: light and mass profiles

Type: refactor
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Difficulty: small
Autonomy: supervised
Priority: high
Status: formalised
Consequence: glance
Epic: pyautogalaxy-profiles-declare-each-profile-once
Phase: 2
Witness: `test_autogalaxy/profiles/test_profile_identity.py` passes with the golden file untouched (including `standard_lp_parent` of the 14 `lmp_linear` classes); `numeric_snapshot.py compare` reports 0 for every array, before and after on one machine; the full PyAutoGalaxy suite passes; the PyAutoLens unit tests pass against the branch.
Review-minutes: 5
Lane: any
Filed: 2026-11-29
Issued: 2026-11-29
Issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/787

Slice 2 of the epic ledger `draft/refactor/autogalaxy/pyautogalaxy_profiles_declare_each_profile_once.md`. Slice 1 (PyAutoGalaxy#786, record `complete/2026/11/profiles-declare-once-s1-derive.md`) added the derivation helper `autogalaxy/profiles/_derive.py`. Its `init_from=` and `signature_from=` keywords exist for this slice and are tested on toy classes.

## What to do

1. **`light_and_mass_profiles.py` (765 lines, 16 classes).**
   - The six two-parent classes become `class X(lp.X, mp.X, LightMassProfile, init_from=(lp.X, mp.X), signature_from=mp.X)`: Gaussian, GaussianGradient, Sersic, SersicGradient, SersicCore, Chameleon. For the gradient classes the first base is `lp.Gaussian` or `lp.Sersic`, as now.
   - The fixed-parameter classes keep their bases (including the repeated `LightMassProfile`) and declare `fixed={"ell_comps": (0.0, 0.0)}` or `fixed={"sersic_index": ...}`.
   - The one declared default: `lmp.Chameleon` keeps `core_radius_1=0.005`, where `mp.Chameleon` has 0.02. Give it `defaults=` and a comment.
   - `LightMassProfile` stays where it is.
2. **`light_linear_and_mass_profiles.py` (642 lines, 14 classes):** the same, with `lp_linear.X` as the light parent.
3. **Remove `lmp_mapping_dict`** from `LightProfileLinear.standard_lp_parent` (`light/linear/abstract.py`). A linear light-and-mass profile's standard counterpart is the class of the same name in `light_and_mass_profiles`; the 14 entries of the dictionary are exactly that rule. The derivation record cannot give it, because neither parent of `lmp_linear.Sersic` is `lmp.Sersic`. The golden file pins all 14 answers.
4. Each class gets a one-line docstring; the parameter documentation is generated from the parents.
5. Report the line counts before and after.

## Not in this slice

`Sph` and fixed-parameter constructors in `light/standard` and `mass/` (slice 3); radial functions (slice 4); anything that changes a name, a signature, a prior, an identifier or a computed value; the golden file; the profile tests.
