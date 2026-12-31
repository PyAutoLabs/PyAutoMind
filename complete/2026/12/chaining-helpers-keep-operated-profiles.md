- completed: 2026-12-31
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/939
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/939

Cloud shift 2026-12-31-pm (`batches/2026-12-31-pm.md`). Merged on the human's command in chat ("2 prm"). Reviewed by a separate agent.

- **What changed:** `basis_no_linear_from` keeps operated profiles operated, so the PSF is not applied twice. `mass_light_dark_basis_from` raises a `ProfileException` for them, because no operated light and mass class exists.
- **Checked before the merge:** `likelihood_runtime_numba_mge_mass.py` in autolens_profiling names the function in its docstring only.
- **Not done:** `draft/bug/autogalaxy/mass_light_dark_basis_loses_what_it_cannot_convert.md`.

## Original prompt

# basis_no_linear_from and mass_light_dark_basis_from turn operated profiles into ordinary ones, so they…

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: refitting with the basis that `basis_no_linear_from` returns for a solved `Basis` of one linear and one linear operated Gaussian gives the chi squared of the fit it came from; today it goes from 4e-15 to 41599.8.
Review-minutes: 4
Unattended: ready
Lane: any

`chaining_util.basis_no_linear_from` makes every profile of a solved `Basis` an `lp.Gaussian`, and `mass_light_dark_basis_from` returns `lmp.Gaussian` or `lmp_linear.Gaussian`. A profile that was operated is then convolved with the PSF a second time. The first was run by the reviewer of PyAutoGalaxy#938 in a PyAutoLens fit; the second was only read. Both are on main and older than that PR, which fixes the same loss in `standard_lp_parent`. Do it after #938 is merged. A code search of the organisation found no caller of `basis_no_linear_from`; decide first whether to keep it.

Source: cloud shift 2026-12-30-pm, review of PyAutoGalaxy#938.

<!-- formalised by the Intake (Conception) Agent on 2026-12-30 from file:/home/user/drafts/basis_no_linear.md -->
