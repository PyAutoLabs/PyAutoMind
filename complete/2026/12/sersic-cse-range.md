- completed: 2026-12-25
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/899 (merged e11ae29eec)
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/899
- approved: merged on the human's message in chat, "make sure on all PyAuto repos all prs are merged up to tondate"
- summary: the fitted range of `mp.Sersic` deflections now scales with the effective radius instead of stopping at about 7 arcsec. The largest error between 7 and 40 arcsec falls from 4e-2 to at most 4e-5 over the tested cases, at the same cost.
- witness: met beyond 7 arcsec. Not met to the letter for n=1, where a few radii inside 7 arcsec are up to 2.5 times worse, at errors of 2.2e-6 or less.
- not fixed: `sersic_index` of 0.9 and below still drifts (draft/bug/autogalaxy/sersic_mass_profiles_with_index_0_9.md), and `SersicGradient` with gradient above 0.5 is unchanged.

## Original prompt

# Sersic deflections drift beyond about 7 arcsec, where the CSE fit stops

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Themes:
- mass-profiles
Difficulty: medium
Autonomy: supervised
Priority: medium
Status: draft
Consequence: judge
Witness: for `mp.Sersic` with sersic_index 1, 4 and 8 and effective_radius 1 and 5, deflections match a direct integral of the convergence to 1e-4 relative out to 40 arcsec, with the accuracy inside 7 arcsec no worse than today.
Review-minutes: 10
Lane: any
Filed: 2026-12-17
Related: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/871 (found there, not fixed there)

## What is wrong

`cse_settings_from` in `autogalaxy/profiles/mass/stellar/sersic.py` caps the largest fitted radius with `0.85 - log10(effective_radius)`, which is about 7 arcsec for every profile size. Beyond it the fit is an extrapolation. Relative error of the deflections against a direct integral, on PyAutoGalaxy main dcd48ed4, ell_comps (0, 0.15):

| sersic_index, effective_radius | 3 arcsec | 7 arcsec | 15 arcsec | 40 arcsec |
|---|---|---|---|---|
| 1, 1 | 3e-9 | 1e-7 | 2e-4 | 1e-3 |
| 4, 1 | 8e-8 | 2e-6 | 9e-4 | 6e-3 |
| 1, 5 | 1e-6 | 3e-5 | 1e-2 | 4e-2 |
| 4, 5 | 2e-7 | 6e-6 | 2e-3 | 4e-3 |
| 8, 5 | 3e-7 | 1e-5 | 5e-3 | 4e-2 |

After https://github.com/PyAutoLabs/PyAutoGalaxy/issues/871 the potential uses the same fit, so it carries the same drift. It matters most for group and cluster galaxies.

## Fix to consider

Scale the cap with the effective radius, and check the accuracy inside 7 arcsec and the conditioning of the fit at the fixed number of CSEs. Any change moves every Sersic deflection slightly, so report by how much.
