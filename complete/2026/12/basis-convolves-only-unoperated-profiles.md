# A Basis convolves only its profiles which are not operated

Shipped 2026-12-31, merged on the human's `/prm`. From the cloud shift 2026-12-30-pm; reviewed independently until no blockers remained. PyAutoLabs/PyAutoGalaxy#938. No issue.

- **Cause.** The first profile of a `Basis` decided for all of them whether the PSF was applied. Confirmed by failing tests: for true intensities of 2.0 and 3.0 the old fit gave 0.30 for the first.
- **Fix.** Each profile is treated by its own type; both orders recover both intensities.
- **Also fixed, found in review.** A solved `lp_linear_operated` profile became an ordinary one and was blurred twice. It now stays operated. Refitting a solved PyAutoLens tracer gave a chi squared of 60184 on main and now gives about 4e-14.
- **Old results.** Fits change only if one `Basis` mixes the two types. A solved tracer already on disk is still blurred twice until it is made again from the fit, and a finished chained search which held such a profile fixed returns its old result unless its output is deleted.

**Not fixed:** `basis_no_linear_from` and `mass_light_dark_basis_from` also drop "operated": `draft/bug/autogalaxy/basis_no_linear_from_and_mass_light.md`.

The pending release of PyAutoGalaxy#938 is on the record `light-profile-gradient-on-a-pixel-centre`.

## Original prompt

# A Basis of linear profiles is treated as operated if its first one is

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Difficulty: small
Autonomy: supervised
Priority: low
Status: formalised
Consequence: judge
Witness: a `Basis` of one `lp_linear` and one `lp_linear_operated` profile gives the same fit in either order, and convolves only the first of the two.
Review-minutes: 5
Unattended: ready
Lane: any

`LightProfileLinearObjFuncList.operated_mapping_matrix_override` (`profiles/light/linear/abstract.py`) looks only at `light_profile_list[0]`. In a `Basis` which mixes `lp_linear` and `lp_linear_operated` profiles, either all of them are convolved with the PSF or none is, depending on the order.

Found by reading the code, not run. First confirm it with a test.

Source: review of PyAutoLabs/PyAutoLens#987, 2026-12-30.

<!-- formalised by the Intake (Conception) Agent on 2026-12-30 from file:/tmp/claude-0/s/601563151859/scratchpad/bugs/mix.md -->
