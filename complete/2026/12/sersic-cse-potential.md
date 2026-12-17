## Shipped

Sersic potential and SersicCore deflections from CSEs: PyAutoLabs/PyAutoGalaxy#872 (issue PyAutoLabs/PyAutoGalaxy#871), merged 2026-12-17.

- Against a direct integral of the convergence, the Sersic deflections (CSE) were right and the potential (30-Gaussian MGE) was wrong: 400% at index 0.5, 9% at 0.6, 1% at 4, 7% at 8, 30% for `SersicGradient` at index 4 with gradient 1 (0.2 to 3 arcsec, effective radius 1).
- The potential of every Sersic profile now sums the closed-form potentials of the CSEs the deflections use, so its gradient is the deflections. New: `MassProfileCSE.potential_2d_via_cse_from`, `MassProfileCSE.potential_via_cse_from`, `CSESpec(amplitude=)`.
- `SersicCore` deflections used a 20-Gaussian MGE, 4% off at 0.2 arcsec with default settings and wrong by millions with `alpha=10`. They now use CSEs too. Existing `SersicCore` mass fits would shift. Its `deflections_2d_via_mge_from` now raises `NotImplementedError`.
- 38 of the 44 new tests fail on the old source. PyAutoGalaxy 3212 passed, 4 skipped, 1 failed (a 30 s time limit in `test_gaussian.py` on a busy machine; passes 3 of 3 alone in about 10 s); PyAutoLens 1475 passed, 1 xfailed; 5 autolens_workspace_test scripts pass; CI green.

Not fixed: the CSE fit stops at about 7 arcsec, and the potential and `SersicCore` deflections now carry that drift. See `draft/bug/autogalaxy/sersic_cse_fit_stops_at_seven_arcsec.md`.

- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/872

## Original prompt

# Sersic potential disagrees with its own deflections at high Sersic index

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Themes:
- mass-profiles
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: active
Issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/871
Issued: 2026-12-17
Consequence: judge
Witness: for `mp.Sersic` with sersic_index 1, 4 and 8, the finite-difference gradient of `potential_2d_from` matches `deflections_yx_2d_from` to 1e-3 relative at 0.2 to 3 effective radii, and the test says which of the two was wrong against a direct integral of the convergence.
Review-minutes: 10
Lane: any
Filed: 2026-12-17
Related: PyAutoGalaxy#869 (found there, not fixed there)

## What is wrong

`mp.Sersic` computes its deflections from a CSE decomposition and its potential from an MGE of the convergence. The two disagree. Measured on PyAutoGalaxy main 05ee792c with effective_radius 1.0 and ell_comps (0.1, 0.05), largest relative |grad psi - alpha|:

| sersic_index | 0.2 to 3 arcsec | 0.05 to 10 arcsec |
|---|---|---|
| 1 | 3e-5 | 4e-4 |
| 4 | 1.3e-2 | 6e-2 |
| 8 | 7e-2 | 2e-1 |

It is the decomposition, not the radial quadrature fixed in #869: the deflections of the potential's own MGE (`mge_spec("potential")`) differ from the public deflections by the same amounts (3.2e-5, 1.3e-2, 7.2e-2), and changing the quadrature nodes moves nothing.

## Likely cause (not yet proven)

`Sersic.mge_spec("potential")` uses 30 Gaussians from effective_radius / 100 to 20 * effective_radius. A high-index profile has mass inside and outside that range. Which of the two routes is closer to the truth has not been checked: compare both against a direct integral of the convergence first.

It matters for time delays and anything else that uses the potential of a Sersic stellar mass. Check the other Sersic profiles (`SersicCore`, `SersicGradient`, the `lmp` versions) for the same range.
