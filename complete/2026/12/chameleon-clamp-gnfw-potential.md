## Shipped

Chameleon gradients at zero ellipticity and the gNFW potential for steep inner slopes: PyAutoLabs/PyAutoGalaxy#870 (issue PyAutoLabs/PyAutoGalaxy#869), merged 2026-12-17.

- Chameleon: the 0.99999 axis-ratio clamp of `lp.Chameleon`, inherited by `lmp.Chameleon`, is removed. Gradients with respect to `ell_comps` at (0, 0) were 210 to 500 times too large and now match finite differences to 2e-7 or better. `lmp.ChameleonSph` deflections equal `mp.ChameleonSph` exactly. Images move by up to 1.3e-5 relative at q = 1, and not at `ell_comps` (0.001, 0) or (0.1, 0.05).
- gNFW potential: see `complete/2026/12/gnfw-mge-potential-steep-slopes.md`.
- 22 of the new tests fail on the old source. PyAutoGalaxy 3170 passed, 4 skipped; PyAutoLens 1475 passed, 1 xfailed; 4 autolens_workspace_test scripts pass; CI green.

This also finishes item 2 of `draft/bug/autogalaxy/q_clamp_and_bare_sqrt_ellipticity_grad_sweep.md`; its dPIE and NFW items stay open. Found on the way: `draft/bug/autogalaxy/sersic_mge_potential_disagrees_with_deflections.md`.

- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/870

## Original prompt

# lmp.ChameleonSph light profile keeps the 0.99999 axis-ratio clamp, biasing its deflections

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Themes:
- mass-profiles
- light-profiles
Difficulty: small
Autonomy: supervised
Priority: low
Status: active
Issued: 2026-12-17
Consequence: judge
Witness: `lmp.Chameleon` / `lmp.ChameleonSph` deflections at ell_comps = 0 match the exact circular limit to 1e-14 relative (as `mp.ChameleonSph` does after #829), and the light profile is exactly circular at ell_comps = 0; any change to light images is reported (expected ~5e-6 at q = 1).
Review-minutes: 10
Unattended: never
Related: PyAutoGalaxy#829 (mass Chameleon clamp removed)
Filed: 2026-12-02
Lane: any

## What is wrong

#829 removed the 0.99999 axis-ratio clamp from the mass `Chameleon`, which only existed because its old deflection formula divided by sqrt(1 - q^2). The light profile `lp.Chameleon` (`autogalaxy/profiles/light/standard/chameleon.py:48`) keeps its own clamp. In the light+mass `lmp.Chameleon`, `lp.Chameleon` comes first in the MRO, so `lmp.ChameleonSph` deflections are still off by 2.8e-7 from exactly circular. They are consistent with the clamped light and convergence, but not exact.

## Fix to consider

Check whether the light formula needs the clamp at all (the #820 / #829 small-e series make q = 1 exact). If not, remove it. Removing it changes light images at q = 1 by about 5e-6, so report that.
