## profiles-declare-once-s4-radial
- issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/791
- completed: 2026-11-30
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/792
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/792
- epic: pyautogalaxy-profiles-declare-each-profile-once (slice 4 of 8)
- summary: New `autogalaxy/profiles/radial.py` with `sersic`, `sersic_constant`, `sersic_core`, `sersic_core_intensity_prime`, `gaussian` and `chameleon`. The light/standard and mass/stellar Sersic, SersicMultipole, SersicGradient, SersicCore, Gaussian and Chameleon profiles call them, multiplying by their amplitude in today's order. The stellar Sersic exposes `convergence_amplitude()` (M × I), used by its CSE path and SersicGradient's CSE and MGE functions. Decision D1 (human, keep exact): the cored-Sersic mass `convergence_func` and the stellar Sersic `convergence_func` are kept as written, with comments. Removed the unreachable light `AbstractSersic.image_2d_via_radii_from`. Merged as 8c61dac4.
- witness: identity golden unchanged; numeric compare 0 on NumPy and JAX (baseline on ae21baef); main-vs-branch sweep of 336 arrays bit-identical (8 Sersic indices, with and without ellipticity, Gaussian and Chameleon variants); full suite 2528 passed; PyAutoLens 1161 passed; CI green.
- traps: `a ** s` and `np.power(a, s)` were checked bit-identical (fast paths at s = 0.5, 1 and 2) for 13 indices at 200,000 radii on NumPy and JAX before merging the light and mass forms. A docstring containing `\Upsilon` must be raw (`\U` is a unicode escape). Inserting an import after "the last `from autogalaxy` line" lands inside a parenthesised import. A main-vs-branch comparison through PYTHONPATH works because PYTHONPATH precedes the editable install; check `autogalaxy.__file__`.
- bugs filed: draft/bug/autogalaxy/lp_sersic_elliptical_effective_radius_nameerror.md; draft/bug/autogalaxy/sersic_gradient_decompose_convergence_via_mge_missing_method.md

## Original prompt

# Profiles declare-once, slice 4: radial functions written once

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
Phase: 4
Witness: `test_autogalaxy/profiles/test_profile_identity.py` passes with the golden file untouched; `numeric_snapshot.py compare` reports 0 for every array on NumPy and JAX (before and after on one machine), or exactly the per-quantity differences the PR states for the call sites the human chose to unify; the full PyAutoGalaxy suite passes; the PyAutoLens unit tests pass against the branch.
Review-minutes: 14
Lane: any
Filed: 2026-11-30
Issued: 2026-11-30
Issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/791

Slice 4 of the epic ledger `draft/refactor/autogalaxy/pyautogalaxy_profiles_declare_each_profile_once.md`, part B. Read part B and "How the planned work fits → New ways to do stars" first.

## What is duplicated today (PyAutoGalaxy ae21baef)

- **Sérsic.**
  - `exp(-k((r/R_e)^(1/n) - 1))` is written in `light/standard/sersic.py` (`Sersic.image_2d_via_radii_from`, via `xp.multiply`/`xp.add`/`xp.power`, and a second unused copy on `AbstractSersic`) and in `mass/stellar/sersic.py` (`image_2d_via_radii_from` and inline in `decompose_convergence_via_cse` with the axis-ratio-scaled `R_e`).
  - `mass/stellar/sersic_gradient.py` writes it twice more, in its MGE and CSE decompositions.
  - `sersic_constant` is written twice, in `light/standard/sersic.py` and `mass/stellar/sersic.py`.
- **Cored Sérsic.**
  - `image_2d_via_radii_from` and `intensity_prime` are copied between `light/standard/sersic_core.py` and `mass/stellar/sersic_core.py`.
  - The mass `convergence_func` writes the profile a third time, in a different algebraic form.
- **Gaussian and Chameleon:** `image_2d_via_radii_from` is copied between `light/standard` and `mass/stellar`. In mass, `axis_ratio` is clamped (0.9999 and 0.99999), so the clamped value must keep reaching the function.

## What to do

1. **`autogalaxy/profiles/radial.py`** holds unit-amplitude functions of `(radii, parameters, xp)`:
   - `sersic` and `sersic_constant`;
   - `sersic_core` and `sersic_core_amplitude` (today's `intensity_prime` divided by the intensity: only if exact, else it takes the intensity);
   - `gaussian`;
   - `chameleon`.
   Each reproduces today's sequence of floating-point operations exactly.
2. **Call sites.** Every call site in `light/standard` and `mass/stellar` calls the shared function and multiplies by its amplitude in today's order. The parameters it reads come from the instance as now (the clamped `axis_ratio` keeps flowing through `self.axis_ratio(xp)`).
3. **Stellar amplitude.**
   - Expose the stellar mass profile's amplitude as one overridable method, so the aperture-normalised and stellar-mass Sérsic profiles of the stars epic (slices 1 and 3) are a subclass and not another copy.
   - The CSE path uses it as `amplitude * f`. `convergence_func` today is `M * (I * f)`: see decision D1.
4. Delete the unused duplicate on `AbstractSersic` if nothing calls it (check PyAutoLens and the workspaces by search first).
5. Run the numeric witness before and after; report the line counts.

## Decision (ruled by the human, 2026-11-30)

D1. **Call sites that cannot be both shared and exact:**
- the cored-Sérsic mass `convergence_func`, which is a different algebraic form of the same profile;
- the stellar Sérsic and gradient `convergence_func`, where `M * (I * f)` differs from the CSE path's `(M * I) * f`.

**Ruled: (a) keep them exact.**
- **(a) keep them exact.** They stay as written, with a comment pointing to the shared function. A third copy of the cored form remains, and the amplitude is "one method" only for the CSE path.
- **(b) unify them** onto the shared function and the single amplitude, stating the measured differences (expected ≤ a few ulp) in the PR.

## Not in this slice

The MGE/CSE interface (slice 5); the MGE gradient bug fixes; the new stars profiles; anything that changes a name, a signature, a prior or an identifier; the golden file; the profile tests.
