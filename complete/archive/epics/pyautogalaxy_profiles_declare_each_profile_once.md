# PyAutoGalaxy profiles: declare each profile once, derive its variants

Type: refactor
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Difficulty: too-large
Autonomy: supervised
Priority: high
Status: formalised
Consequence: judge
Witness: `identity_snapshot.py` reports the same class path, constructor signature, base classes, default priors and model identifier for every public profile class before and after each slice (184 names, 146 with an identifier, at PyAutoGalaxy 800806ef), and `numeric_snapshot.py compare` reports 0 for all 733 arrays (165 classes; image, convergence, deflections, potential; NumPy and JAX).
Review-minutes: 14
Unattended: needs-slicing
Lane: any

## Request (human, 2026-11-29)

"We previously did a refactor agent review of PyAuto, and the profiles module of PyAutoGalaxy was targetted as the main area for improvement, but it seems like that plan got lost. The main point was that we could repackage all the different packages in a way that retained the same API but used far less code, noting how much repetition there is amongst standard, linear, operated etc. Have another go at doing that ... The goal should be not to change the unique id of lens models and thus keep the model composition aspect the same. Improving the CSE and MGE interface to avoid repetition is also a good idea. There are a few planned issues: make sure they can naturally fit into the redesigned mass profile module. This includes the MST sheet extension to mass profiles and the new ways to do stars and dark matter."

The earlier plan is not in Mind (searched `draft/`, `complete/`, `ideas.md`, `planned.md`, `epics.md`, 2026-11-29). This prompt replaces it. It is a plan to be implemented in a separate session; nothing in PyAutoGalaxy has been changed.

## What is there now

Measured on PyAutoGalaxy main 800806ef (2026-11-29), `autogalaxy/profiles/`: 22,496 lines, 198 classes.

| | |
|---|---|
| Classes that define nothing but `__init__` | 131 of 198, 4,689 lines |
| Lines inside `__init__` methods (signature, copied parameter docs, pass-through) | 6,130 |
| Docstring lines | 9,154 |
| `light/linear` + `light/snr` + `light_and_mass_profiles.py` + `light_linear_and_mass_profiles.py` | 3,462 lines, 67 of their 70 classes are `__init__` only |
| Prior configs for the linear, operated and linear-operated variants | 1,312 lines; of the 107 entries that have a parent entry, 101 are exact copies of it |
| `MGEDecomposer(mass_profile=self)` built inside a method | 13 times in 5 files, with 11 hand-written log-spaced sigma grids |
| Tests under `test_autogalaxy/profiles` | 17,600 lines |

The repetition has five sources.

1. **Variants of a light profile.** `lp_linear.X` is `lp.X` with `intensity` fixed to 1; `lp_snr.X` is `lp.X` with `intensity` replaced by `signal_to_noise_ratio`; `lp_operated.X` and `lp_linear_operated.X` add a marker base. Each restates the constructor and its parameter docs.
2. **`Sph` and fixed-parameter classes.** `XSph` is `X` with `ell_comps` fixed to (0, 0); `Exponential` and `DevVaucouleurs` are `Sersic` with `sersic_index` fixed; `Isothermal` is `PowerLaw` with `slope` fixed; `NFW` is `gNFW` with `inner_slope` fixed; `NFWMCRLudlowSph` is `NFWMCRScatterLudlowSph` with `scatter_sigma` fixed. Each restates the constructor in every namespace it appears in.
3. **Light and mass profiles.** `lmp.X(lp.X, mp.X, LightMassProfile)` and `lmp_linear.X(lp_linear.X, mp.X, LightMassProfile)` restate the mass profile's constructor and call both parents: 1,407 lines for 31 classes.
4. **The same radial function written in the light and the stellar mass package.** The Sérsic profile is written in `light/standard/sersic.py`, and three times in `mass/stellar/sersic.py` (`image_2d_via_radii_from`, `convergence_func` through it, and inline in `decompose_convergence_via_cse`); `sersic_constant` twice; the cored Sérsic three times; Gaussian and Chameleon twice each.
5. **Decomposition boilerplate.** CSE is a mixin (`mass/abstract/cse.py`) for which each profile writes three wrappers. MGE is a helper object (`mass/abstract/mge.py`) that each method builds again, after rebuilding its own sigma grid and restating `three_D` and `ellipticity_convention`.

Derivability was measured, not assumed. Of 179 variant-to-parent relationships checked, 168 have a constructor signature that follows exactly from the parent's (same names, order, defaults and annotations); the other 11 differ only in a default value or are listed under "Exceptions" below.

## What must not change

A model's identifier is the md5 of a walk over `af.Model` (`autofit/mapper/identifier.py`). For a profile it hashes:

- the class path, `cls.__module__ + "." + cls.__qualname__` (`autonerves.class_path.get_class_path`);
- the constructor argument names, in order (they are the prior attributes of the model);
- each default prior: its class name and limits. Priors are found by `autonerves` (`json_prior/config.py`, `directory_config.family`) walking the class and then its `__bases__` depth-first, looking in `config/priors/<module path>.yaml` under the class name, so the result depends on the base classes and their order.

The same class path is written into `model.json` and into pickled samples, and is imported back when a result is loaded. So for every public class reachable from `ag.lp`, `ag.lp_linear`, `ag.lp_operated`, `ag.lp_linear_operated`, `ag.lp_snr`, `ag.lp_basis`, `ag.mp`, `ag.lmp`, `ag.lmp_linear` and `ag.ps`:

1. `__module__` and `__qualname__` stay as they are. **No public class moves to another file.** The files stay; their contents shrink.
2. The constructor signature stays: names, order, defaults, annotations.
3. `__bases__` stays, in order (so the MRO, every `isinstance` answer and the prior lookup stay).
4. The default priors and the identifier of `af.Model(cls)` stay.
5. What the class computes stays, on NumPy and on JAX.
6. Names other code imports stay importable from where they are now: `MGEDecomposer` (also public as `ag.mp.MGEDecomposer`), `MassProfileCSE`, `cse_settings_from`, `AbstractSersic`, `AbstractgNFW`, `mcr_util`, `LightProfileLinear`, `LightProfileOperated`, `LightProfileSNR`, `LightMassProfile`, `StellarProfile`, `DarkProfile`, `deflections_memo`, `check_operated_only`, `psi_from`.

Points 1 to 4 are checked by `identity_snapshot.py`, point 5 by `numeric_snapshot.py` and the existing tests. Both scripts are in `draft/refactor/autogalaxy/profiles_declare_once_evidence/` with the baseline taken at 800806ef.

## The design

### A. One mechanism that derives a constructor

Every case in sources 1 to 3 is the same operation: build a class from parent classes by a stated change to the constructor. The parameters of the operation:

- `fixed`: parameters removed from the signature and passed as a given value (`intensity=1.0`, `ell_comps=(0.0, 0.0)`, `sersic_index=1.0`, `scatter_sigma=0.0`);
- `added`: parameters put at the front (`signal_to_noise_ratio`);
- `init_from` and `signature_from`: which parent constructors are called and whose parameter order the signature takes (for `lmp`, both parents are called and the mass profile's order is used);
- `defaults`: a default that differs from the parent's;
- `after_init`: a further constructor called afterwards (the SNR mixin).

The derived `__init__` is compiled from generated source, as `dataclasses` does, so it is an ordinary function with a real signature. `inspect.getfullargspec`, `typing.get_type_hints`, PyAutoFit, the JAX pytree registration and `deflections_memo._init_argument_names_from` see what they see for a hand-written constructor.

Recommended surface: keywords on an ordinary class statement, read by `__init_subclass__` on `GeometryProfile` (`profiles/geometry_profiles.py`, the root of every light and mass profile):

```python
# light/linear/sersic.py
class Sersic(lp.Sersic, LightProfileLinear, fixed={"intensity": 1.0}):
    """The elliptical Sersic light profile, with its intensity solved for by the inversion."""

class SersicSph(Sersic, fixed={"ell_comps": (0.0, 0.0)}):
    """The spherical Sersic light profile, with its intensity solved for by the inversion."""

# light_and_mass_profiles.py
class Sersic(lp.Sersic, mp.Sersic, LightMassProfile,
             init_from=(lp.Sersic, mp.Sersic), signature_from=mp.Sersic):
    """The elliptical Sersic light and mass profile."""

class Exponential(Sersic, LightMassProfile, fixed={"sersic_index": 1.0}):
    """The elliptical exponential light and mass profile."""
```

A class statement keeps `__module__`, `__qualname__`, pickling, "go to definition" and the docs pages working with no extra code. The parameter section of the docstring is assembled from the parents' entries for the parameters that remain, so `help()` and Sphinx show it and it is written once. (Several of today's copies are wrong: `lmp.Gaussian` documents `effective_radius`, `lp_snr.GaussianSph` documents an `intensity` it does not take.)

The helper also records what a class was derived from. `LightProfileLinear.standard_lp_parent` then reads that record, and the 14-entry `lmp_mapping_dict` and the `__name__.endswith("Sph")` test in `light/linear/abstract.py` go (its docstring already asks for this).

**Prototype result** (`derive.py`, 88 lines; `prove_derive.py`; `prove_class_statement.py`). 91 existing classes (3,479 lines) were rebuilt from one declaration each and compared with the hand-written class:

- class path, base classes, default priors: 91 of 91 identical;
- model identifier: 72 of 72 identical (the other 19 have no identifier today either: SNR profiles and shapelets have no prior config);
- constructor signature: 90 of 91; default instance: 81 of 82 (the two misses are the exceptions below);
- for `lp_linear.Sersic`, `lp_linear.SersicSph`, `lmp.Sersic` and `lmp.Exponential` in the class-statement form: identifier, MRO, image and deflections identical.

Slice A alone takes those 3,479 lines to about 350, plus the helper.

**Exceptions, kept hand-written or given a `defaults=`:**

- `lp_linear.ShapeletPolarSph` takes `phi`; its parent's `Sph` rule would drop it.
- `mp.dPIEMassSph`, `mp.dPIEMassB0Sph`, `mp.SMBH`: not a fixed-parameter case.
- Default values that differ from the parent's and must be stated: `radius_break` (0.025 in `lp.SersicCore`; 0.01 in `lp.SersicCoreSph`, `lp.ExponentialCore`, `lp_linear.SersicCore`, `lp_snr.SersicCore`), `core_radius_1` (0.02 in `mp.Chameleon`; 0.005 in `lmp.Chameleon`).
- `lp_snr.ExponentialSph` (see "Found on the way").
- A class with extra statements in `__init__` (for example `mp.SersicCoreSph` re-assigns four attributes) is read before it is converted.

Mass `Sph` classes and fixed-parameter classes that also override methods (`IsothermalSph`, `NFW`, `NFWSph`) keep their methods and lose only the constructor.

### B. Radial functions written once

Put each radial profile in one place as a plain function of `(radii, parameters, xp)` with unit amplitude: Sérsic (and `sersic_constant`), cored Sérsic (and `intensity_prime`), Gaussian, Chameleon. The suggested home is `autogalaxy/profiles/radial.py`, imported by both `light/standard/` and `mass/stellar/`. The light profile multiplies by `_intensity`; the stellar mass profile multiplies by one amplitude, today `mass_to_light_ratio * intensity`, exposed as a single overridable method instead of being written at three places in `mass/stellar/sersic.py`.

No class changes base, so the identity witness is untouched. The numeric witness target is 0: keep the order of the multiplications at each call site. If a call site cannot be made exact, the difference (expect a few ulp) is stated in the PR.

### C. One interface to MGE and CSE

Today a profile says how it is decomposed by repeating code. It should say it once, as data, and the base class should do the rest.

- `MassProfile` (or one mixin in `mass/abstract/`) provides `deflections_2d_via_mge_from`, `convergence_2d_via_mge_from`, `potential_2d_via_mge_from`, `deflections_2d_via_cse_from` and `convergence_2d_via_cse_from`, with the decorators they carry today.
- A profile overrides one small method per engine that returns a frozen spec:
  - `mge_spec(quantity, xp)` gives `radii_min`, `radii_max`, the number of Gaussians, `three_D`, `ellipticity_convention`. `quantity` is needed because some profiles use different grids: stellar `Sersic` uses `effective_radius / 100` to `* 20` with 30 Gaussians for the potential, `SersicCore` uses `/ 50` to `* 20` with 20 for deflections.
  - `cse_spec(xp)` gives the radial function, `radii_min`, `radii_max`, `total_cses`, `sample_points` (what `cse_settings_from` computes for Sérsic; 30 and 60 for NFW).
- `MGEDecomposer` and `MassProfileCSE` keep their names and methods and become the engines the base class calls. `MGEDecomposer(mass_profile=...)` still works for anyone using it directly.

This removes the 13 constructions and 11 sigma grids (`cnfw.py` 6, `gnfw.py` 3, `dual_pseudo_isothermal_potential.py` 2, `sersic.py` 1, `sersic_core.py` 1), the three wrappers in `nfw.py`, `sersic.py` and `sersic_gradient.py`, and the `super(MassProfileCSE, self).__init__()` calls. It also gives one switch per profile between the engines, and a place to add a decomposition to a profile that has none.

Hazards: every grid, count and flag is copied exactly per profile and quantity; the decorator stack each public method ends up with is unchanged (today the profile method and the decomposer method are both decorated); `gNFW` has its own inner-mass correction on top of the MGE (in `gnfw.py`, around `_mge_sigmas_from`) which stays as it is. The numeric witness covers all of it.

### D. A dark matter profile is a shape and a parameterisation

`mass/dark/` has nine shapes (`gNFW`, `gNFWSph`, `NFW`, `NFWSph`, `NFWTruncatedSph`, `cNFW`, `cNFWSph`, `KaplinghatCoredNFWSph`, `YangSIDMSph`) in native parameters (`kappa_s`, `scale_radius`, ...) and 18 classes that are a shape under another parameterisation: mass at 200 with the Duffy or Ludlow relation, with or without scatter; virial mass and concentration. Each of the 18 hand-writes "store my inputs, call a conversion function, pass native parameters to the shape", and the conversion functions each recompute the critical surface density and kpc per arcsec (`mcr_util.py`, `nfw_virial_mass_conc.py`, `gnfw_virial_mass_conc.py`, `gnfw_virial_mass_gnfw_conc.py`, `kaplinghat_mcr.py`, `yang24_mcr.py`).

Make the pattern explicit:

- a parameterised class declares its shape, its own parameters and one pure function `native_from(**parameters) -> dict` of native parameters; a shared constructor stores the inputs and calls the shape. The scatter-free classes are `fixed={"scatter_sigma": 0.0}` of the scatter classes through mechanism A (four are already written that way by hand);
- one helper returns the lensing units for a pair of redshifts (critical surface density, kpc per arcsec, critical density) and every conversion function uses it. This overlaps `draft/refactor/autogalaxy/one_cosmology_module_across_pyautogalaxy_and_pya.md`: build the helper on that prompt's single cosmology object if it has landed, and tell that task about the helper if it has not.

Constructor signatures, stored attributes and where the conversion happens (in the constructor) do not change.

### E. One sum over a list of mass profiles

`Basis` (`profiles/basis.py`) sums convergence, potential and deflections over its `profile_list`; `MassProfileAggregate` (`galaxy/mass_aggregate.py`) does the same over named attributes for `Galaxy` and `MassField`. Both go through `deflections_memo`. Move the sum into one function in `mass/abstract/` that takes a list of profiles, and have both call it. (`Basis` sums over `profile_list`, not `mass_profile_list`; keep that.)

### F. Prior configs

The lookup already falls back from a class to its bases. 101 of the 107 entries under `config/priors/light/linear`, `light/operated` and `light/linear_operated` are identical to the parent class's entry, so deleting them changes no prior and no identifier. The six that differ stay (see "Found on the way"). The identity witness proves it. Workspaces carry their own copies of these files; those are not part of this task.

## How the planned work fits

**The mass-sheet frame** (`draft/feature/autogalaxy/stars_gnfw_lens_model_in_the_mass_s2_the_mass_sheet_frame.md`). `MassSheetFrame(profile_list, eps, theta_ap)` in `mass/sheets/` wraps a list of mass profiles and needs their summed deflections, convergence and potential through `deflections_memo`, a `profile_list` handled as `Basis` handles it (centre from the first profile, pytree registration), and a ring evaluation on 192 points. Part E gives it the sum, so the frame is its own algebra and nothing else. The frame relies on deflections being linear in an overall amplitude, and its design says one amplitude per frame is fixed; parts B and D give every stellar and dark shape one named amplitude, which is what a later check of that rule would read. Nothing in this refactor blocks the frame as designed (settled 2026-11-26; do not reopen it).

**New ways to do stars** (slices 1 and 3 of the same epic). The aperture-normalised Sérsic and the Sérsic by stellar mass are the Sérsic shape with a different amplitude. With part B they are a subclass that overrides the amplitude method and adds its own parameters; today they would be a fourth and fifth copy of the Sérsic function. "Usable as a mass-only profile" already holds for `mp.Sersic` and is unaffected.

**New ways to do dark matter.** The gNFW by aperture mass and by M200 are parameterisations of `gNFWSph`: with part D each is a `native_from` function and a declaration, and the M200 forms take their critical density from the shared units helper as `gNFWVirialMassConcSph` does. The shared JAX-safe 2F1 helper of slice 1 belongs beside `mcr_util.py`; `gnfw.py` already works around `jax.scipy.special.hyp2f1` and should call the same helper.

**`PIEMass.potential_2d_from`** (`draft/feature/autogalaxy/piemass_potential.md`) asks for "a new convergence-MGE hook". With part C that is an `mge_spec` on `PIEMass` and `potential_2d_from = potential_2d_via_mge_from`.

**MGE gradient bugs** (`draft/bug/autogalaxy/gnfw_mge_potential_gradient_drifts_for_steep_slopes.md`, `mge_deflections_reverse_mode_nan_at_grid_centre.md`, `q_clamp_and_bare_sqrt_ellipticity_grad_sweep.md`). They are fixes inside the engine; after part C each is made once and reaches every profile. They change numbers, so they are not part of this task, and they should land after part C, not during it.

**The combined effective Einstein radius** (`draft/feature/autogalaxy/add_a_combined_profile_effective_einstein_radius.md`) sums enclosed mass over a galaxy's profiles and is independent of this refactor.

Suggested order against the stars epic: slices 0 to 3 here touch no mass maths and can run first or alongside. Slices 4 and 5 here (parts B and C) should land before epic slice 1, so its new profiles are written once in the new form. Slice 6 here (part D) defines the pattern that epic slices 1 and 3 are its first new users of; do it immediately before them.

## Slices

Each is one PR, revertible alone, with the witness run before and after on the same machine and the two outputs in the PR.

0. **Pin.** Move `identity_snapshot.py` into `test_autogalaxy/profiles/` as a test against a committed golden file, and add `standard_lp_parent` of every linear class to it. Keep `numeric_snapshot.py` as a script (its arrays depend on the platform's maths libraries, so compare on one machine instead of committing them). *Witness:* the new test passes on unchanged main.
1. **The derivation helper and the light variants** (part A): `light/linear`, `light/operated`, `light/linear_operated`, `light/snr`; `standard_lp_parent` from the record. *Witness:* identity and numeric witnesses identical; `lp_instance_from` tests pass.
2. **Light and mass profiles** (part A): `light_and_mass_profiles.py`, `light_linear_and_mass_profiles.py`; remove `lmp_mapping_dict`. *Witness:* as slice 1.
3. **`Sph` and fixed-parameter constructors** in `light/standard`, `mass/stellar`, `mass/total`, `mass/dark`, `mass/point` (part A). *Witness:* as slice 1. *Depends:* 1.
4. **Radial functions** (part B). *Witness:* identity identical; numeric 0, or the stated few-ulp differences.
5. **MGE and CSE interface** (part C). *Witness:* identity identical; numeric 0 for every mass profile on both backends.
6. **Dark matter parameterisations and the units helper** (part D). *Witness:* identity identical, including instance attributes; numeric 0.
7. **Sum over a profile list** (part E) and **prior config de-duplication** (part F). *Witness:* identity identical; `Basis`, `Galaxy` and `MassField` tests pass.

Slices 1 to 3 and 7 are `glance` once slice 0 is in; 4 to 6 are `judge`. After each slice run the PyAutoLens unit tests and the workspace smoke tests against the branch: PyAutoLens imports profile internals by module path (the list in "What must not change", point 6).

Not sliced here: the 17,600 lines of profile tests repeat the same pattern per variant and could be parametrised, but tests are the witness for this work and should not move while it is in progress.

## Found on the way (not refactors; keep the behaviour, file each separately if wanted)

1. `lp_snr.ExponentialSph()` starts with `intensity = 0.1`; every other SNR profile starts at 0.0 (its constructor does not pass `intensity=0.0`). `set_intensity_from` overwrites it before use.
2. Defaults that differ between a profile and its variants: `radius_break` and `core_radius_1`, as listed under "Exceptions".
3. Priors that differ between a profile and its variants: `lp.Sersic.ell_comps` is a `Gaussian` with limits where `lp_linear.Sersic` and `lp_operated.Sersic` use `TruncatedGaussian`; the upper limit of `sigma` differs between `lp.Gaussian` and `lp_operated.Gaussian`, and between `lp_linear.Gaussian` and `lp_linear_operated.Gaussian`. Making them agree would change identifiers.
4. `mp.NFWTruncatedMCRDuffySph` does not store `redshift_object` or `redshift_source`; `mp.NFWMCRDuffySph` and the Ludlow classes do.
5. `mp.PIEMass`, `mp.NFWMCRScatterLudlow` and `mp.gNFWVirialMassgNFWConcSph` have no prior config, so `af.Model(cls)` cannot give them default priors.
6. Under JAX on an irregular grid, 31 of the 733 evaluations in the numeric snapshot raise today (for example `potential_2d_from` of the stellar Sérsic family and of `dPIEPotential`, `convergence_2d_from` of `gNFW`). The snapshot records them as absent, so it will report if one starts or stops working.

## Decisions (ruled by the maintainer, 2026-11-29)

The maintainer accepted the plan and its four recommendations as written. They are closed: do not reopen them in the implementing session.

1. **The surface of mechanism A: class statements with keywords**, as shown in part A. Runtime tools (`inspect`, Jupyter `?`, Sphinx, PyAutoFit) see the exact signature. A static analyser sees the class and its bases and infers the constructor of the first base, so an IDE still offers `intensity` on a linear profile; that is accepted. Considered and not chosen: factory calls (`Sersic = linear(lp.Sersic)`; less to read, invisible to static tools) and generated source files checked in (exact for static tools, no reduction in lines).
2. **Derived parameter docs.** A variant's parameter documentation is assembled from its parents instead of written per class.
3. **Part F.** The 101 identical variant prior entries are deleted in the library. Workspace copies are a separate task, not filed.
4. **The items under "Found on the way"** are each kept as they are in this task. None has been filed as a bug.

## Evidence

`draft/refactor/autogalaxy/profiles_declare_once_evidence/` (see its `README.txt`): `identity_snapshot.py`, `identity_baseline.json` (800806ef), `numeric_snapshot.py`, `derive.py`, `prove_derive.py`, `prove_class_statement.py`. They run against editable installs of PyAutoFit, PyAutoArray and PyAutoGalaxy. Retake both baselines at the commit the work starts from.

## Not in this task

Anything that alters a public name, a constructor's arguments, a prior, an identifier or a computed value; the profile tests; workspace configs and scripts; the features and bug fixes named in "How the planned work fits".

<!-- formalised by the Intake (Conception) Agent on 2026-11-29 from file:/tmp/claude-0/-home-user/248b4f4c-3a46-5319-9187-c61fca391bba/scratchpad/work/intake.md -->

## Retired from epics.md (2026-11-30)

## pyautogalaxy-profiles-declare-each-profile-once
- title: PyAutoGalaxy profiles — declare each profile once and derive its variants (linear, operated, SNR, Sph, light-and-mass), one radial function per shape, one MGE/CSE interface, dark-matter parameterisations, with class paths, signatures, priors and model identifiers unchanged
- ledger: draft/refactor/autogalaxy/pyautogalaxy_profiles_declare_each_profile_once.md
- status: COMPLETE 2026-11-30 — all eight slices merged in PyAutoGalaxy: s0 pin #784, s1 derivation helper + light variants #786, s2 light-and-mass #788, s3 Sph/fixed #790, s4 radial functions #792 (D1 keep exact), s5 MGE/CSE interface #794 (D2 pass xp), s6 dark parameterisations + units helper #797 (D3 eight uniform), s7 profile sum + prior de-duplication #799; records complete/2026/11/profiles-declare-once-s{0..7}-*.md; follow-ups filed: draft/bug/autogalaxy/lp_sersic_elliptical_effective_radius_nameerror.md, draft/bug/autogalaxy/sersic_gradient_decompose_convergence_via_mge_missing_method.md, draft/maintenance/workspaces/workspace_prior_configs_drop_variant_duplicates.md
- notes: eight slices from the ledger's `## Slices`, one PyAutoGalaxy PR each, in order: 0 pin (identity golden test) → 1 derivation helper + light variants → 2 light-and-mass profiles → 3 Sph/fixed-parameter constructors → 4 radial functions → 5 MGE/CSE interface → 6 dark-matter parameterisations + units helper → 7 sum over a profile list + prior-config de-duplication. Each slice's child prompt (`Epic:`/`Phase:` header) is filed when the one before it merges, with the baselines retaken at that commit. Tiers: 0 judge; 1–3 and 7 glance; 4–6 judge. `batch slice` refused the 8-way cut (2–4 children cap) and misread tiers 4–6, so children are written by hand. Slices 4–5 land before stars-gnfw-lens-model-in-the-mass slice 1; slice 6 immediately before its slices 1 and 3. Design and the four 2026-11-29 decisions are closed.
