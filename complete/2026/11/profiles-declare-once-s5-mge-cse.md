## profiles-declare-once-s5-mge-cse
- issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/793
- completed: 2026-11-30
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/794
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/794
- epic: pyautogalaxy-profiles-declare-each-profile-once (slice 5 of 8)
- summary: MGE: `MGESpec` and `MassProfile.mge_spec(quantity)`, with engine methods (`deflections_2d_via_mge_from` public and undecorated; `_convergence_2d_via_mge_from` and `_potential_2d_via_mge_from` undecorated; public methods keep their decorators). The 13 `MGEDecomposer` constructions and 11 sigma grids (Sersic, SersicCore, cNFW, cNFWSph, gNFW, dPIEPotential(Sph)) are now specs; cNFWSph and dPIEPotentialSph inherit instead of copying. CSE: `CSESpec` and `MassProfileCSE.cse_spec`; the two decorated wrappers and `decompose_convergence_via_cse` are written once; the `super(MassProfileCSE, self).__init__()` calls are removed, so NFW is a declaration (`fixed={"inner_slope": 1.0}`). D2 (pass xp): the Sersic-family CSE convergence decomposes on JAX (≤ 7.6e-12 relative; NumPy unchanged). Merged as c5c862b3.
- witness: identity golden unchanged; numeric compare 0 on NumPy and JAX (baseline on 8c61dac4); main-vs-branch MGE/CSE sweep: 512 common entries bit-identical except the 20 D2 cases; full suite 2529 passed; PyAutoLens 1161 passed; CI green.
- traps: the decomposer's public methods are decorated, so the profile-side engines must be undecorated or the grid is transformed twice. `hasattr`-driven checks see `deflections_2d_via_mge_from` on every mass profile now (it raises NotImplementedError without a spec). black 26 restyles unrelated lines, so cse.py was rebuilt from main plus the four intended changes. A NaN-aware `np.array_equal` crashes on string error arrays.

## Original prompt

# Profiles declare-once, slice 5: one interface to MGE and CSE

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
Phase: 5
Witness: `test_autogalaxy/profiles/test_profile_identity.py` passes with the golden file untouched; `numeric_snapshot.py compare` reports 0 for every mass profile on NumPy and JAX (before and after on one machine); a main-vs-branch sweep of the MGE and CSE profiles (Sersic, SersicCore, SersicGradient, NFW, gNFW, cNFW, dPIEPotential and their Sph forms, over several parameter sets) is bit-identical; the full PyAutoGalaxy suite and the PyAutoLens unit tests pass against the branch.
Review-minutes: 14
Lane: any
Filed: 2026-11-30
Issued: 2026-11-30
Issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/793

Slice 5 of the epic ledger `draft/refactor/autogalaxy/pyautogalaxy_profiles_declare_each_profile_once.md`, part C. Read part C and its hazards first.

## What is there now (PyAutoGalaxy 8c61dac4)

**MGE.** `MGEDecomposer(mass_profile=self)` is built 13 times in 5 files, each after a hand-written log-spaced sigma grid:

| profile | quantities | grid | n | convention | 3D |
|---|---|---|---|---|---|
| `mp.Sersic` (stellar) | potential | R_e/100 to R_e·20 | 30 | circularised | no |
| `mp.SersicCore` | deflections | R_e/50 to R_e·20 | 20 | circularised | no |
| `cNFW` | deflections, convergence, potential, `convergence_func` | r_s/1000 to r_s·200 | 20 | major | yes |
| `cNFWSph` | convergence, potential (copies of cNFW's) | same | 20 | major | yes |
| `gNFW` | deflections, potential, inner-mass deficit | `_mge_sigmas_from`: r_s/20000 to r_s·200 | 30 | major | yes |
| `dPIEPotential`, `dPIEPotentialSph` | potential | max(r_a, 0.001)/10 to r_s·20 | 30 | major | no |

`SersicCore` inherits the Sersic potential grid. `cNFW.convergence_func` uses the private `_convergence_2d_via_mge_from` with `sigmas_factor=1.0`.

**CSE.** The stellar `AbstractSersic` and `NFW` each write the same two decorated wrappers, `deflections_2d_via_cse_from` and `convergence_2d_via_cse_from`, around `MassProfileCSE`. The Sersic's convergence wrapper does not pass `xp` on; NFW's does. Each writes `decompose_convergence_via_cse` (Sersic, SersicGradient and NFW) around `_decompose_convergence_via_cse_from`. Both call `super(MassProfileCSE, self).__init__()`, which only reaches the class after the mixin in the MRO.

## Plan

1. **`MGESpec`** (frozen; in `mass/abstract/mge.py`): `radii_min`, `radii_max`, `total_gaussians`, `ellipticity_convention`, `three_D`, and `sigmas(xp)` giving `exp(linspace(log(radii_min), log(radii_max), total_gaussians))` with today's operations.
2. **`MassProfile` gains `mge_spec(quantity, xp)`.** `quantity` is `"deflections"`, `"convergence"` or `"potential"`. By default it raises: the profile has no MGE decomposition.
3. **MassProfile gains three undecorated engine methods** that build the decomposer once from the spec: `_deflections_2d_via_mge_from`, `_convergence_2d_via_mge_from_spec` and `_potential_2d_via_mge_from`.
   - Each profile's public method keeps its decorator stack exactly and its body becomes a one-line call. Today the profile method and the decomposer method are both decorated; that stays.
   - The undecorated public `deflections_2d_via_mge_from` (SersicCore, cNFW, gNFW) is written once on `MassProfile`. gNFW overrides it to add its inner-mass correction, which stays as it is.
4. **The MGE profiles declare specs instead of grids.** `cNFWSph` drops its copies of cNFW's methods and inherits them. `gNFW._mge_sigmas_from` becomes its spec. `cNFW.convergence_func` and `gNFW._inner_mass_deficit_from` read the spec.
5. **`MassProfileCSE` gains the two decorated wrappers** (written once, removed from Sersic and NFW) and a `cse_spec(grid_radii, xp)` hook. The hook returns the function, `radii_min`, `radii_max`, `total_cses` and `sample_points`, and `decompose_convergence_via_cse` is written once from it.
6. **Remove the `super(MassProfileCSE, self).__init__()` calls** after checking what they reach (nothing but `object.__init__` / `StellarProfile`).
7. **`MGEDecomposer` and `MassProfileCSE` keep their names and methods.** `MGEDecomposer(mass_profile=...)` still works for direct users.

## Decision (ruled by the human, 2026-11-30)

D2. The stellar Sersic's `convergence_2d_via_cse_from` does not pass `xp` to the engine, so on JAX it decomposes with NumPy; NFW's passes it. Writing the wrapper once means choosing one:
**Ruled: (a) pass `xp`.**
- **(a) pass `xp`** (NFW's behaviour): NumPy is unchanged; the Sersic CSE convergence becomes JAX-traceable.
- **(b) keep the Sersic's behaviour**, with a per-class override.

Neither is evaluated by the numeric witness (`convergence_2d_from` of the Sersic does not go through CSE).

## Not in this slice

The MGE gradient bug fixes (`draft/bug/autogalaxy/gnfw_mge_potential_gradient_drifts_for_steep_slopes.md`, `mge_deflections_reverse_mode_nan_at_grid_centre.md`, `q_clamp_and_bare_sqrt_ellipticity_grad_sweep.md`); `SersicGradient.decompose_convergence_via_mge` (filed as `draft/bug/autogalaxy/sersic_gradient_decompose_convergence_via_mge_missing_method.md`); `PIEMass.potential_2d_from` (`draft/feature/autogalaxy/piemass_potential.md`, which becomes an `mge_spec` once this lands); anything that changes a name, a signature, a prior, an identifier or a computed value.
