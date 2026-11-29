## mass-profile-centres-p3b
- issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/774
- completed: 2026-11-29
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/775
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/775

- **Last PR of the mass-profile centre work** (#769/#770 → #771/#772 + PyAutoLens#903/#904 → #774/#775). The witness `test_centre_behaviour.py` has an empty KNOWN_FAILURES (27 → 0). The NumPy-only profiles (IsothermalCore, PowerLawCore, KaplinghatCoredNFW*, YangSIDM*) skip their JAX cases with a reason pointing to the traceability draft.
- **Fixes:**
  - NFWSph ψ uses a `log1p(−x²/(2(1+s)))·ln(x²/(2(1+s)))` / `ln²(x/2)+arctan²` form, with `xp` passed through (main was NaN at 0 and wrong by 1e9× near 1e-6 r_s from cancellation).
  - dPIEMass `_pi05` is cancellation-free (≤ 8e-15 vs mpmath, 1e-12″–1e4″; NumPy's complex `log1p` and JAX's complex sinh/cosh lose precision near 0, so they are built from real functions).
  - The PowerLawCore ψ integrand is written via expm1/log1p.
  - dPIEPotential κ(0) = 3.0 (finite).
  - Kaplinghat/Yang use α = κ(0)·r below 1e-6 × the core scale. The plan's "π κ(0) r" was wrong; α/r → mean κ → κ(0).
  - `ell_comps` at e = 0 is nudged for NFW, PIEMass, dPIEMassB0 and dPIEPotential.
- **Values:** deflections are bit-identical to main; ψ and κ move only at the centre (NaN → finite) or at main's own error points; under JAX with traced e = (0,0), NFW moves ≤ 4e-9 (the nudge). No existing expected value changed.
- **Validation:** `test_autogalaxy` 2170 passed / 16 skipped; `test_autolens` 1184 passed (no companion needed); targeted smoke 15/15; independent mpmath NFWSph ψ check ≤ 1.5e-16 from r = 0 to 10 r_s. CI green; Heart dev-ship gate GREEN.
- **Known limitations, documented:**
  - PIEMass/dPIEMassB0 keep the 1e-5 ellipticity clip, so their `ell_comps` gradient below it is finite but meaningless. Follow-up: `draft/bug/autogalaxy/piemass_dpiemassb0_meaningful_ell_comps_gradient.md`.
  - Elliptical NFW is not differentiable at exactly e = 0.
  - PowerLawBroken's `ell_comps` can't be traced (axis ratio computed in `__init__`).
- **Trap:** the shared Mind checkout held a running shift's uncommitted batch file, so `prompt_sync_push` refused. Mind writes went through a temp worktree on origin/main (see [syncPushSweeps]).

## Original prompt

# `@PyAutoGalaxy` mass profile centres, phase 3 PR 2: dark profiles, ψ(0) and ellipticity gradients

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Difficulty: medium
Autonomy: supervised
Priority: medium
Status: formalised
Consequence: judge
Witness: `test_autogalaxy/profiles/mass/test_centre_behaviour.py` has no strict xfails left: every remaining case is either fixed or a JAX case skipped with a stated NumPy-only reason, and `psi_centre_np` passes for every profile
Review-minutes: 20
Unattended: ready
Lane: any
Issued: 2026-11-29

- Status: split out of `mass-profile-centres-p3` at close-out. PR 1 shipped in
  `complete/2026/11/mass-profile-centres-p3.md` (PyAutoGalaxy#772, PyAutoLens#904; issue
  PyAutoGalaxy#771, now closed). Phases 1–2 are in `complete/2026/11/mass-profile-centres.md`
  (PyAutoGalaxy#769/#770). This is what remains: steps 10–13 of the #771 plan, plus one item PR 1 found.

## The agreed convention (human rulings, PyAutoGalaxy#769 comment 7247810690)

- α(0) = 0 for cored and singular profiles. No clamps, cut-offs or softening near the centre.
- Use a double-`where` so `jax.grad` is finite at r = 0. `SphProfile._safe_radial_grid_from` /
  `_cartesian_grid_via_radial_safe_from` in `geometry_profiles.py` are the helpers.
- κ = +inf is allowed for singular profiles. ψ(0) is finite for all profiles; point mass ψ(0) = 0 by convention.
- The JAX-untraceable profiles are documented as NumPy-only. Making them traceable is
  `draft/bug/autogalaxy/make_the_six_jax_untraceable_mass_profiles.md`.

## What to do

The full plan with line pointers is in the PyAutoGalaxy#771 issue body, steps 10–13. Re-run
`python test_autogalaxy/profiles/mass/centre_audit.py --markdown` on main first; line numbers may have moved.

1. **Kaplinghat and Yang** (`dark/kaplinghat.py`, `dark/yang24.py`, NumPy path): replace the
   `radius <= 1e-8: return 0` cut-offs with the small-r limit α ≈ π κ(0) r (or a series), so the
   deflection is continuous to 0. Leave the JAX path unwired.
2. **ψ(0):**
   - **`dark/nfw.py` potential:** write it as `ln((1+s)/2)·ln(x²/(2(1+s)))` with `s = √(1−x²)`, 0 at x = 0, and pass `xp` through (it currently uses `np.real`).
   - **`total/dual_pseudo_isothermal_mass.py` `_pi05`:** guard z = 0.
   - **`total/power_law_core.py` potential:** guard eta = 0. This also covers the Sph forms, which inherit the quad potential.
3. **`dPIEPotential` κ(0) is NaN** (found in PR 1). The `asymm_term` in `total/dual_pseudo_isothermal_potential.py`
   is 0/0 at r = 0. The profile is cored, so κ(0) must be finite.
4. **Ellipticity gradients at e = 0**, mass-profile sites only, using the `convert._nudge_off_origin` pattern:
   `dark/nfw.py` (`e_autolens`), `total/dual_pseudo_isothermal_mass.py` (PIEMass, dPIEMassB0 `_ellip`;
   reconsider the 1e-5 clip), and `total/dual_pseudo_isothermal_potential.py` (`_ellip`).
5. **NumPy-only:** add docstrings to `IsothermalCore`, `PowerLawCore`, `KaplinghatCoredNFW*` and `YangSIDM*`.
   The witness skips their JAX cases (`grad_centre`, `small_radii_jax`) with that reason instead of xfailing them.
6. **Tests:**
   - Remove the KNOWN_FAILURES entries each fix clears.
   - Add mpmath-pinned accuracy tests to `test_centre_accuracy.py`.
   - Report a table of how much values move (max |Δα| and Δψ on 100×100 and 101×101 grids at 0.05″, and along a radial line).
   - Run the full `test_autogalaxy`, the dependant `test_autolens` (watch for fixtures evaluated exactly on a
     profile centre: PyAutoLens#903 and #904), and `pyauto-heart smoke --targeted`.

## Notes from PR 1

- **`PowerLawCoreSph` with a core radius of exactly 0:** values are correct, but the JAX gradient is not guaranteed.
- **`SMBHBinary`:** with the point-mass softening removed, a grid point within ~1e-16″ of a black hole now gets
  the true 1/r deflection. In the default binary, sin(π) round-off puts one 6e-17″ from a 101×101 pixel.

Out of scope: the point solver; the Sersic CSE mismatch and JAX traceability (both have their own drafts);
`sqrt(e1²+e2²)` outside mass profiles.
