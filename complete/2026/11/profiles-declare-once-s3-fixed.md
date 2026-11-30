## profiles-declare-once-s3-fixed
- issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/789
- completed: 2026-11-30
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/790
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/790
- epic: pyautogalaxy-profiles-declare-each-profile-once (slice 3 of 8)
- summary: 40 fixed-parameter classes in `light/standard` and `mass/` (Sph `ell_comps`; `sersic_index`; `slope=2.0`; `core_radius=0.0`; `scatter_sigma=0.0`) are now class-statement derivations, keeping their methods and class docstrings (net −921 lines in those packages). Declared defaults: `radius_break=0.01` on lp.SersicCoreSph and lp.ExponentialCore; `ra=0.1`, `b0=1.0` on mp.dPIEMassB0Sph. `_derive` now yields one `Parameters` section when a class docstring has its own (the class's entries are preferred and `References` is kept after it). Parameter docs were added to the four scatter MCR parents and PowerLawBroken. Merged as ae21baef.
- witness: identity golden unchanged; numeric compare 0 on NumPy and JAX (baseline on 6779e480); full suite 2528 passed; PyAutoLens 1161 passed against the branch; CI 3.12, 3.13, nojax and docs-build green.
- traps: the conversion was scripted by syntax tree (scratchpad tools/convert_s3.py). Appending constructor summaries to rich class docstrings put them after References, so the original class docstrings were restored where the summary only repeated them. A multi-line docstring written by a script needs every line indented, or cleandoc stops finding the Parameters section. Not pure pass-throughs but equivalent: MoffatSph and ShapeletPolarSph (parent default ell_comps), the cored Sersic Sph classes (redundant re-assignments), cNFWSph and the dPIE Sph classes (attributes set after a defaulted parent call). Kept hand-written: lp.Sersic, lp.PointSource and MassProfile (their docs are the parameter source), NFW (CSE mixin; slice 5), and the MCR parameterisations (slice 6).
- notes: Done on the human's "do next phase or slice" without a separate plan hold; the plan is in the prompt and in issue #789. GitHub MCP was retired mid-session; merge and close-out ran on `gh api` REST.

## Original prompt

# Profiles declare-once, slice 3: Sph and fixed-parameter constructors

Type: refactor
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Difficulty: medium
Autonomy: supervised
Priority: high
Status: formalised
Consequence: glance
Epic: pyautogalaxy-profiles-declare-each-profile-once
Phase: 3
Witness: `test_autogalaxy/profiles/test_profile_identity.py` passes with the golden file untouched; `numeric_snapshot.py compare` reports 0 for every array, before and after on one machine; every derived profile documents every parameter with a single `Parameters` section (`test_derive.py`); the full PyAutoGalaxy suite passes; the PyAutoLens unit tests pass against the branch.
Review-minutes: 8
Lane: any
Filed: 2026-11-29
Issued: 2026-11-29
Issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/789

Slice 3 of the epic ledger `draft/refactor/autogalaxy/pyautogalaxy_profiles_declare_each_profile_once.md`. It uses the helper from slice 1 (PyAutoGalaxy#786). The human asked for it directly after slice 2 merged ("do next phase or slice"), so the plan below was filed with the work.

## What to do

Convert the 40 classes in `light/standard` and `mass/` whose constructor only restates a parent's with a parameter fixed. Each one becomes a class statement with keywords; the class keeps its methods.

- **`light/standard` (15):**
  - `fixed={"ell_comps": (0.0, 0.0)}`: ChameleonSph, DevVaucouleursSph, ElsonFreeFallSph, ExponentialSph, GaussianSph, SersicSph, the three shapelet Sph classes, MoffatSph and ExponentialCoreSph.
  - SersicCoreSph: the same with `defaults={"radius_break": 0.01}`.
  - DevVaucouleurs and Exponential fix `sersic_index`.
  - ExponentialCore fixes `sersic_index=1.0` with `defaults={"radius_break": 0.01}`.
- **`mass/` (25):**
  - `fixed={"ell_comps": (0.0, 0.0)}`: the Sph classes of the stellar, total and dark profiles (ChameleonSph, DevVaucouleursSph, ExponentialSph, SersicSph, SersicGradientSph, SersicCoreSph, IsothermalSph, PowerLawSph, PowerLawCoreSph, PowerLawBrokenSph, NFWSph, gNFWSph, cNFWSph, dPIEPotentialSph).
  - dPIEMassB0Sph: the same with `defaults={"ra": 0.1, "b0": 1.0}`.
  - Isothermal, IsothermalCore and IsothermalCoreSph fix `slope=2.0`; PowerLaw fixes `core_radius=0.0`; DevVaucouleurs and Exponential fix `sersic_index`.
  - The four scatter-free MCR classes (NFWMCRLudlowSph, NFWTruncatedMCRLudlowSph, cNFWMCRLudlow, cNFWMCRLudlowSph) fix `scatter_sigma=0.0`.
- **Constructors that are not pure pass-throughs, read before converting:**
  - MoffatSph and ShapeletPolarSph leave `ell_comps` at the parent's (0, 0) default.
  - The cored Sersic Sph classes re-assign four attributes the parent already sets.
  - cNFWSph and the dPIE Sph classes call the parent with defaults and then set their own attributes.
  - All of these give the same instance when derived; the numeric witness proves it.
- **Kept hand-written:**
  - base profiles whose docstrings are the parameter documentation (`lp.Sersic`, `lp.PointSource`, `MassProfile`);
  - `NFW`, whose constructor also calls the CSE mixin's (slice 5);
  - the dark-matter parameterisations that compute their native parameters (slice 6);
  - the profiles with real constructors.
- **Docstrings:**
  - Keep each class's existing docstring. Where a class had none, the removed constructor's summary becomes it.
  - The helper now handles a class docstring that has its own `Parameters` section: its entries are preferred, and the generated section sits before later sections such as `References`, so there is one `Parameters` section.
  - Document the parameters of the parents that had none (the four scatter MCR classes and `PowerLawBroken`), so their derived children are documented.

## Not in this slice

Radial functions (slice 4), the MGE/CSE interface (slice 5), the dark-matter parameterisations (slice 6); anything that changes a name, a signature, a prior, an identifier or a computed value; the golden file; the profile tests.
