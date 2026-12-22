# Sersic mass profiles with index 0.9 or below, and SersicGradient with gradient…

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Blocked-by: PyAutoGalaxy#899
Consequence: judge
Witness: Sersic deflections match the direct integral to 1e-3 relative from 0.01 to 40 arcsec for n = 0.5, 0.6, 0.8 and 0.9 with effective radii from 0.1 to 20 arcsec, and SersicGradient does the same for gradients of 0.6, 1.0 and 1.5; the ranges that already pass are unchanged.
Review-minutes: 9
Unattended: ready
Lane: any

Sersic mass profiles with index 0.9 or below, and SersicGradient with gradient above 0.5, have inaccurate deflections

PyAutoGalaxy#899 fixed the Sersic deflections beyond about 7 arcsec for index above 0.9 and gradient up to 0.5. It left two other ranges of the same CSE decomposition (`cse_settings_from` in `autogalaxy/profiles/mass/stellar/sersic.py`) unchanged. Both are the same on main before #899.

## 1. Sersic index 0.9 or below

The deflections drift outside the decomposition's own outer cutoff. Worst relative error against the direct integral, over effective radii of 0.1 to 20 arcsec:

| index n | worst error |
|---|---|
| 0.5 | up to 0.4 |
| 0.6 | up to 9e-2 |
| 0.8 | up to 6e-3 (7 to 40 arcsec) |

It is worst for small effective radii.

## 2. SersicGradient with mass-to-light gradient above 0.5

It uses a separate radial range. At gradient 1.5 the deflections are 1e-3 to 1e-2 off at most radii.

## Notes

- Start after PyAutoGalaxy#899 merges, since it edits the same function. Its regression test `test__deflections_and_potential__match_direct_integral_at_large_radii` in `test_sersic_cse_potential.py` is the pattern to extend.
- Keep NumPy and JAX in agreement and check the inner radii too, because spreading the same number of components over a wider range costs accuracy there.
- Model values will change for these ranges, so the PR needs a release note.

<!-- formalised by the Intake (Conception) Agent on 2026-12-22 from file:/tmp/claude-0/s/385619322880/scratchpad/intake/sersic.txt -->
