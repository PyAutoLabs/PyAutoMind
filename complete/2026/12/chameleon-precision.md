`Chameleon` deflections lost relative precision with radius (main's error was up to 7e-10 at |ell_comps| 0.9, and 3.3e-9 far out). The 0.99999 q clamp also biased circular profiles by 3e-7 to 5e-6. Fixed in PyAutoGalaxy#829:

- The deflections reuse the #820 cancellation-free unit-PIE helpers, with the far minor-axis arctanh denominator formed without cancellation.
- The potential uses the same e-over-e series.
- The clamp is removed.
- The worst error against 50-digit mpmath is 3.2e-15, including exactly circular.

Validation: PyAutoGalaxy 2699 passed.

Left: the `lmp.ChameleonSph` light profile keeps its own clamp (2.8e-7 bias); a zero-core potential is NaN (already the case before).

- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/829

## Original prompt

# Chameleon deflections lose precision far from the centre and are biased by the q clamp when circular

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Themes:
- mass-profiles
Difficulty: small
Autonomy: supervised
Priority: low
Status: draft
Consequence: judge
Witness: `Chameleon` and `ChameleonSph` deflections agree with an mpmath evaluation of the same closed form (and, at ell_comps = 0, with the exact circular limit) to 1e-14 relative over |ell_comps| 0 to 0.9, several position angles and core radii, and radii 1e-3 to 1e4 x core_radius_1, on NumPy and JAX; the ell_comps gradient is finite at (0, 0); results elsewhere change only by the old code's own error (dense-grid report).
Review-minutes: 10
Unattended: never
Related: PyAutoGalaxy#819 / #820 (the same fix for the elliptical dPIE), found by the 2026-12-02 elliptical-profile scan
Filed: 2026-12-02
Issued: 2026-12-02
Issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/826
Lane: any

## What is wrong

`autogalaxy/profiles/mass/stellar/chameleon.py` `deflections_2d_via_analytic_from` is M/L * I * [PIE(s0) - PIE(s1)]: the difference of two cored isothermal ellipsoids in arctan / arctanh form, cores s_i = 2 core_radius_i / (1 + q), with prefactor 2 q / ((1 + q) sqrt(1 - q^2)). It has two small faults (PyAutoGalaxy main 34ca9ce1, NumPy, class defaults core_radius_0 = 0.01, core_radius_1 = 0.02):

1. **Far-field cancellation.** The two pieces are subtracted directly, so the relative error grows with radius. Against a 50-digit mpmath evaluation of the same formula: e = 0.1: 1.3e-14 at r = 1, 6.7e-14 at 10, 2.4e-12 at 100, 2.5e-11 at 1000; e = 0.6: 1.6e-13 at r = 1, 8.3e-13 at 10, 2.0e-11 at 100, 4.4e-11 at 1000.
2. **Circular bias from the q clamp.** The formula divides by sqrt(1 - q^2), so the axis ratio is clamped to 0.99999 at ell_comps = (0, 0). `ChameleonSph` and `Chameleon(ell_comps=(0, 0))` both return (0.00116402, 0.00155202) at (0.3, 0.4) but differ from the exact circular limit by 3.1e-7 relative.

Small, but systematic: a circular Chameleon is not exactly the circular profile, and far-field deflections (used by MGE / multi-galaxy models and large grids) carry avoidable error.

## Fix to consider

PyAutoGalaxy#820 already solved both problems for the elliptical dPIE in `dual_pseudo_isothermal_mass.py`: the unit PIE in Keeton (2001) form, with a small-e^2 series (`_arctan_e_over_e`, `_arctanh_e_over_e`) that is exact through q = 1 with no clamp, and the PIE(a) - PIE(b) difference taken through the arctan / arctanh difference identities. Chameleon is the same unit PIE (core s = 2 c / (1 + q), amplitude 2 q / (1 + q)) times M/L * I, so it can reuse those helpers directly; check the core-radius convention and that `ChameleonSph` then needs no clamp.

## Rules

No default changes; report the largest change over a dense grid; re-run the mass-profile tests.
