## mass-profile-centres-p3
- issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/771
- completed: 2026-11-29
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/772
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/904
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/772
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/904
- scope recorded: PR 1 of 2 (#771 plan steps 1–9, 14–15). PR 2 was re-filed as `draft/bug/autogalaxy/mass_profile_centres_phase3_pr2.md`.

- **PR 1 (PyAutoGalaxy#772):** exact centre behaviour for the total, sheet and point profiles, using the #769 convention and #770's safe-radius helpers.
  - PowerLawSph, elliptical PowerLaw/PowerLawIntermediate (the `+1e-16` floor gave α(0) = (0.50, 0.81)).
  - PowerLawBroken(Sph): elliptical NaN for r ≤ 1e-5″ came from `u^n` overflow × boolean mask in complex64 series. Fixed with `xp.where`, complex128 and a safe z.
  - PowerLawCoreSph/IsothermalCoreSph: an expm1/log1p form of α/r; `jax.grad` = −κ(0).
  - IsothermalSph (arctan2(0,0) gave α(0) = (0, 2E)), PowerLawMultipole, MassSheet, ExternalPotential (Cartesian).
  - PointMass/SMBH: `+1e-20` removed, guard only at r = 0, ψ(0) = 0 by convention.
  - SMBHBinary: was missing `xp` passthrough; now JAX-traceable.
  - dPIEPotential(Sph): closed-form α/R; the Sph form is now JAX-traceable.
  - `isothermal.psi_from` (Chameleon): centre-only guard.
  - The witness gained `psi_centre_np` and 26 mpmath-pinned tests; xfails went from 45 to 27.
- **PyAutoLens#904:** three tests evaluated a default IsothermalSph exactly at its centre (the 7x7 mask's central pixel, and a time-delay position at (0, 0)). They were re-pinned: −22600.8 → −18307.3, −41.87 → −40.02, and model-image pixel 4 −0.50/2.00 → −1.50/3.00 (the sum is unchanged). That PR had to merge with or after #772.
- **Trap:** the canonical PyAutoLens checkout was 2 commits behind origin (missing #903), so one test looked like it "also fails on main". Fast-forward canonical checkouts before using them as the "main" comparison.
- **Validation:** `test_autogalaxy` 2112 passed / 27 xfailed with no existing expected value changed; `test_autolens` 1184 passed. Targeted smoke: autolens 14/14, autolens_test 10/10 (incl. smbh.py), euclid 2/2. CI green; Heart dev-ship gate GREEN.
- **Edge case of the point-mass ruling:** in the default SMBHBinary, one black hole sits 6e-17″ from a 101×101 pixel (sin π round-off), which now gets the true 1/r deflection (4.4e14; the softening gave 164).
- **Gotcha:** the system `gh` on this laptop needs a git cwd even with `--repo` (`could not determine base repo`), and lacks `pr checks --json`. Run gh from a checkout and use `pr view --json statusCheckRollup`.

## Original prompt

# `@PyAutoGalaxy` mass profile centres, phase 3: the remaining profiles at r = 0

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Difficulty: large
Autonomy: supervised
Priority: medium
Status: formalised
Consequence: judge
Witness: every remaining strict xfail in `test_autogalaxy/profiles/mass/test_centre_behaviour.py` is removed or turned into a documented NumPy-only skip, and ψ(0) is finite for every profile
Review-minutes: 25
Unattended: ready
Lane: any
Issued: 2026-11-29

- Status: split out of `mass-profile-centres` at close-out. Phases 1–2 shipped in
  `complete/2026/11/mass-profile-centres.md` (PyAutoGalaxy#770, PyAutoLens#903; issue
  PyAutoGalaxy#769, now closed). This is what remains.

## The agreed convention (human rulings, PyAutoGalaxy#769 comment 7247810690)

1. Cored or centrally finite-density profiles: α(0) = 0 exactly, approached continuously by stable
   algebra or a series. No clamps or hard cut-offs.
2. Singular profiles: α(0) = 0 by convention (the symmetric average of a direction-dependent limit),
   stated in the docstring. No softening that makes a false core larger than float round-off.
3. Gradients: use the double-`where` pattern, so `jax.grad` is finite at r = 0. Phase 2 added
   `SphProfile._safe_radial_grid_from` / `_cartesian_grid_via_radial_safe_from` for this.
4. κ = +inf is allowed at the centre of singular profiles; ψ(0) must be finite for every profile.
5. Point mass / SMBH: remove the `+1e-20` softening of r² (`point.py` L60/68) and guard only at
   exactly r = 0.
6. JAX-untraceable profiles (`IsothermalCore`, `PowerLawCore`, `KaplinghatCoredNFW*`, `YangSIDM*`,
   `SMBHBinary`, `dPIEPotentialSph`): fix their r = 0 values and document them as NumPy-only. Making
   them traceable is the separate draft `draft/bug/autogalaxy/make_the_six_jax_untraceable_mass_profiles.md`.

## What to do

Work from the phase 1 audit (#769 comment 7247141999, sections A–C) and re-run
`python test_autogalaxy/profiles/mass/centre_audit.py --markdown` on main to get the current table.
The witness (45 strict xfails at the end of phase 2) marks every case left:

- **Power-law family:** `PowerLawSph` (NaN at r = 0); elliptical `PowerLaw` (finite but
  direction-arbitrary α(0) ≈ (0.50, 0.81)); `PowerLawBroken(Sph)` (NaN at r = 0, and NaN for every
  r ≤ 1e-5″ in NumPy for the elliptical form); `PowerLawMultipole` (gradient); and the cored
  `IsothermalCoreSph` / `PowerLawCoreSph` (NaN at r = 0, exactly 0 for r ≤ 1e-10″ from cancellation).
- **Point mass / SMBH:** convention item 5.
- **Kaplinghat and Yang:** α = 0 for r ≤ 1e-8″ (`KaplinghatCoredNFW*`, clamps x ≥ 1e-8 / 1e-5) and
  for r ≤ 3e-7″ (`YangSIDM*`).
- **dPIEPotential(Sph):** NaN at r = 0, and a slope break at 1e-8″.
- **Gradients:** `MassSheet` and `ExternalPotential` (linear in the grid, but NaN through
  `sqrt`/`arctan2`), `IsothermalSph`, and the remaining `*Sph` gradient NaNs in section C.
- **ψ(0):** NaN or inf at r = 0 for `NFWSph` and its spherical variants and for every dPIEMass variant.
- **NumPy-only docstrings** for the six untraceable profiles (item 6). The witness should skip their JAX
  cases with that reason rather than xfail them.
- **Left open by phase 2:**
  - `ell_comps` gradients are NaN at exactly e = 0, from `sqrt(e1² + e2²)`.
  - `isothermal.psi_from` keeps `+1e-16` for Chameleon, so a Chameleon with core radius 0 would get a
    false core.
  - Near-circular elliptical NFW (e ≈ 1e-5) loses about 1e-11 relative precision at small r.

## Rules

- Plan first. Say which workspace or test baselines move and by how much: phase 2's PR body has the table
  format (max |Δα| on 100×100 and 101×101 grids at 0.05″, and along a radial line from 1e-6 r_s).
- Check the JAX path as well as NumPy. A `where` guard that hides a NaN value can still give NaN
  gradients.
- Run the dependant `test_autolens` suite. A positions test whose fixture sits exactly on a symmetry
  axis can flip on round-off; PyAutoLens#903 fixed one such fixture.
- Out of scope: the point solver itself, the Sersic CSE NumPy/JAX mismatch
  (`draft/bug/autogalaxy/sersic_family_cse_deflections_disagree_between_n.md`), and JAX traceability.
