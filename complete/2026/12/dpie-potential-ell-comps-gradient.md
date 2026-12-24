## dpie-potential-ell-comps-gradient
- completed: 2026-12-24
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/923 (merged aed413bfdf)
- approved: cloud Growth run of 12 bugs, launched by the human 2026-12-24; merged on the human's message "merge the green PRs in the right order"
- review: by the orchestrating session, not a separate review agent; CI green. Before merging, the 15 PRs of the run were merged together and all four library suites run: PyAutoArray, PyAutoGalaxy (3791) and PyAutoLens (1657) passed with no failure; PyAutoFit had only the 18 failures main has in that container. The merged mains equal the tested trees.
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/923
- summary: The ell_comps gradient of the dPIE potential was up to 1000 times too large below 1e-5 ellipticity, including at (0, 0). It is now interpolated to the exact circular potential. Spherical dPIE potentials move by up to 1e-5 relative. The rest of the sweep was measured on main and needs no change: the bare square roots are already fixed, the 0.99999 clamps act only at extreme ellipticity, and __model_constraint__ is never differentiated. Follow-ups filed: dpie_potential_profile_fails_under_jax, dpie_potential_nan_at_default_zero_core.

## Original prompt

# Same-class q-clamp and bare-sqrt ellipticity gradient sites (follow-up to PyAutoGalaxy#631)

Type: bug
Target: @PyAutoGalaxy
Filed: 2026-09-27
Lane: any

#631 (PR #634) fixed jax.grad NaN at zero components in convert.py and removed the Isothermal q<=0.99999
clamp (series near q->1). The same classes remain elsewhere:

1. dPIE clamps: `MAX_ELLIP = 0.99999` in `dual_pseudo_isothermal_mass.py:362`, `:668`, `dual_pseudo_isothermal_potential.py:100` (zero radial gradient near the clamp edge).
2. Chameleon clamps: done, see `complete/2026/12/chameleon-clamp-gnfw-potential.md` (PyAutoGalaxy#870, merged 2026-12-17). The mass profile clamp went in #829.
3. MGE/Gaussian: done, see `complete/2026/12/mge-clamp-ell-comps-gradient.md` (PyAutoGalaxy#862, merged 2026-12-16).
4. Bare `sqrt(e0**2 + e1**2)` (NaN grad at ell_comps=0): `nfw.py:99,248,294`, `dual_pseudo_isothermal_mass.py:358,664`, `dual_pseudo_isothermal_potential.py:99`, `geometry_profiles.py:279` (`__model_constraint__`), `nfw_mcr_scatter.py:65` (NumPy only).
5. Pattern: `convert._nudge_off_origin` for the sqrt sites; a series near the limit for each clamp. Prove each with grad-vs-FD and a bit-identity check away from the limit; expect symmetric knife-edge pins to move (see PyAutoLens#754).

## Evidence added 2026-12-16: the Chameleon clamp (item 2) gives a wrong gradient, not only a zero one

The cause found for item 3 applies here: the clamp freezes q while the position angle stays live, so the gradient
across the direction of `ell_comps` is too large by (clamp |e|) / |e|. For `lp.Chameleon` and `lmp.Chameleon` (traced
`ell_comps`, clamp at 0.99999) the JAX Jacobian at exactly (0, 0) is about 300-500 times the one at (0, 1e-3).
