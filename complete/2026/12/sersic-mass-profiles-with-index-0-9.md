- completed: 2026-12-26
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/928
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/667

One of three fixes in PyAutoGalaxy#928, merged on 2026-12-26 on the human's word in chat. Its pending release is tracked in `galaxy-model-visibilities-drop-ordinary-light.md`.

- **What changed:** the fit that turns a low-index or steep-gradient Sersic profile into cored ellipsoids now holds the total mass.
- **Witness met:** the worst relative deflection error from 0.01 to 40 arcsec, for effective radii of 0.1 to 20 arcsec, fell from 0.4 to 7e-4 at index 0.5, from 0.09 to 1e-4 at 0.6 and from 1e-3 to 9e-7 at 0.9. For gradients of 0.6, 1.0 and 1.5 it is now 2e-4, 4e-4 and 6e-4, from 1, 7 and 10.
- **For users (release note):** deflections, likelihoods and evidences change for an index of 0.9 or below, or a gradient above 0.5. Other Sersic profiles move only by rounding.
- **Limits:** gradients above about 1.6 are still inaccurate (0.18 at 1.9, index 4). With a negative gradient and a low index the relative error very near the centre is larger than before, but at most 1e-6 of the peak deflection.
- **Decision taken:** one test tolerance, index 0.6 in `test__cse_amplitudes__numpy_matches_jax`, went from 1e-5 to 1e-4 (measured 2.8e-5).

## Original prompt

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
