- completed: 2026-12-25
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/926
- library-pr: https://github.com/PyAutoLabs/PyAutoLens/pull/986
- workspace-pr: https://github.com/PyAutoLabs/autolens_workspace/pull/773
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/926
- pending-release: PyAutoLens@https://github.com/PyAutoLabs/PyAutoLens/pull/986

All four phases merged on 2026-12-25, in this order: PyAutoGalaxy#926, PyAutoLens#986, autolens_workspace#773. There was no GitHub issue.

- The default cosmology is `Planck18`, set only in `default_cosmology()`.
- Mass profiles use the cosmology of their `Tracer` or analysis, fixed or free, and a user never inputs one. A profile given a different one raises a `ProfileException`.
- `Ludlow16`, `Duffy08` and `LOSSampler` read the same object. `cosmology_astropy` and `cosmology_name_colossus` are removed.
- The dPIE `H0` / `Om0` arguments work with a `FutureWarning` for one release.
- Default NFW deflections move by at most 0.4% and dPIE deflections by 0.04% in the cases tried.

## Broken on main by these merges

The new default broke two `autolens_workspace_test` scripts and three `autolens_profiling` tests, and the removed arguments broke `los/simulator.py` in `autolens_workspace_developer`. The fixes are in autolens_workspace_test#405, autolens_profiling#587 and autolens_workspace_developer#156, merged the same day. So did the PRs which bring the other repos in step: autogalaxy_workspace#300, HowToLens#146, HowToGalaxy#112, autogalaxy_workspace_test#146, autolens_visualization#29 and autolens_assistant#217. The remaining work is in `draft/refactor/autogalaxy/cosmology_module_follow_ups.md`.

## Original prompt

# One cosmology module across PyAutoGalaxy and PyAutoLens; remove `cosmology_astropy`

Type: refactor
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
- PyAutoLens
- autolens_workspace
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: planned
Consequence: judge
Witness: in PyAutoGalaxy and PyAutoLens source (tests excluded), `grep -rn "cosmology_astropy\|cosmology_name_colossus\|PLANCK15_COSMOLOGY"` finds nothing; `ag.cosmo.default_cosmology()` is the only place the default is set; a `Tracer` with a free `Om0` changes the `kappa_s` of an `NFWM200` given no cosmology; and a LOSSampler halo count with a non-Planck `FlatLambdaCDM` differs from the default count.
Review-minutes: 20
Unattended: never
Lane: any

## Request (human, verbatim, 2026-11-20)

"An issue which fixes the different and inconsistent cosmologies going around the source code, which make various dark matter profiles confusing but also lead to inputs like cosmology_astropy which should not exist if cosmology is one unified module through PyautoLens and PyAutoGalaxy"

## Request (human, verbatim, 2026-12-25)

"Let's sort out the cosmology classes through the source code and PyAuto ecosystem. NFW stuff depends on Planck 15, other objects support input cosmology, we have classes that allow them to be free. I want us to get to the point where all these things are easily chosen and used without hard deepenencies. I like, as the sourxe code does, PyAuto having its own Cosmology objects which helps with making them free."

On the plan: "I approve all go in auto mode but bump default cosmology to 2026 or appropriate more recent and take the hit on sorting out all the NFW. Add it to profiles but dont make ut change the user facing API as in they dont need to think about cosmology when defening a mass profile"

## Problem

The `Tracer`, the analyses and `af.Model(al.cosmo.FlatLambdaCDM)` took a cosmology, but no mass profile could receive it. Changing or freeing the cosmology updated the ray-tracing while the NFW, dPIE and concentration relations silently stayed on their own hard-coded values.

## Decisions

1. **Profiles follow the `Tracer`.** Profiles have an optional `cosmology=None` as their last argument. Unset, they use the cosmology of the lens system they are in, so a user never inputs one. A profile given a cosmology that differs from that of its `Tracer` raises a `ProfileException`.
2. **The default is `Planck18`,** set only in `default_cosmology()`. It was `Planck15`. No newer standard is agreed: the 2025-26 CMB + DESI combinations are in mild tension. NFW results move slightly.
3. **dPIE `H0` / `Om0` are deprecated for one release,** with a `FutureWarning`, then removed.
4. **New model identifiers are accepted,** so existing fits of these profiles start in new output folders.
5. **A scalar `m_nu` is the total neutrino mass** (it was per species, so three times the intended mass).

## Phases

1. **Cosmology module** (PyAutoGalaxy): `Planck18`, `FlatwCDM`, `sigma8` and `ns`, presets whose parameters can be replaced or freed, one default, no stale distance cache.
2. **Mass profiles** (PyAutoGalaxy, PyAutoLens): the optional `cosmology` argument, and the `Tracer` handing its own to every unset profile, with JAX gradients.
3. **Halo relations and line of sight** (PyAutoGalaxy, PyAutoLens): `Ludlow16`, `Duffy08` and `LOSSampler` read the same object. `cosmology_astropy` and `cosmology_name_colossus` are removed.
4. **Workspace** (autolens_workspace): the `H0` / `Om0` pins are removed and `scripts/guides/modeling/cosmology.py` is added, which fits a free `Om0` with an NFW halo.

## Status, 2026-12-25

All four phases are written on branch `claude/epic-archimedes-fgmt47` of PyAutoGalaxy, PyAutoLens and autolens_workspace. The PyAutoLens suite passes. The PyAutoGalaxy suite has only the 16 `test__lmp_linear__result_keeps_the_mass_of_the_fit` failures it had before. The pull requests merge in this order: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/926, https://github.com/PyAutoLabs/PyAutoLens/pull/986, https://github.com/PyAutoLabs/autolens_workspace/pull/773.

## Follow-ups

- `autolens_workspace_developer` `los/simulator.py` uses the removed `cosmology_name_colossus` / `cosmology_astropy`, so it fails once PyAutoLens merges.
- Pinned `H0` / `Om0` still work with a warning in HowToLens (chapter 4, tutorials 4 and 5) and `autolens_profiling` (5 files). Remove them before the deprecated arguments go.
- Explicit `Planck15` remains in `autogalaxy_workspace`, `autolens_workspace_test`, HowToGalaxy, HowToLens, `autolens_assistant` and `euclid_strong_lens_modeling_pipeline`. It is valid, but is no longer the default, so check each is deliberate.
- A profile still takes its own `redshift_object` and `redshift_source`, which are not checked against its `Galaxy` and `Tracer`.
- `PointSolver` fits have no gradient with respect to a free cosmology.
- `gNFWVirialMassgNFWConcSph` and `NFWMCRScatterLudlow` have no prior config, so `af.Model` of them needs every prior set by hand.

<!-- formalised by the Intake (Conception) Agent on 2026-11-20 from file:/tmp/claude-1000/-home-jammy-Code-PyAutoLabs/86b988f9-7d16-4d09-8865-10a9d166d677/scratchpad/cosmo_intake.md -->
