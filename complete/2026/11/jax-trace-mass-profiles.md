## jax-trace-mass-profiles
- issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/778
- completed: 2026-11-29
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/781
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/782
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/781
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/782

- **Outcome:** no mass profile is NumPy-only any more. The witness `NUMPY_ONLY` set is deleted.
- **PR 1 (#781), PowerLawCore / IsothermalCore:** the quad loops are replaced by `_quadrature_integrals_from`, a two-panel Gauss-Legendre rule (split at u = 0.25; 40 + 24 nodes). The inner panel absorbs the (s²+u r²)^(−(γ−1)/2) weight by an expm1/log1p change of variable; the outer panel grades nodes towards u = 1 on the q² scale.
  - Accuracy vs mpmath over 4,320 points: deflection ≤ 1.2e-12, potential ≤ 1.4e-10.
  - NumPy is ~200–600× faster.
  - Movement from main is main's own quad error (up to 6.3e-4 at 15.8″).
- **PR 2 (#782), Kaplinghat / Yang (+ MCR):** NFW analytic plus one Gauss-Legendre integral of the compact excess density per quantity (4 × 32 nodes; r = r_c sinh v inside R, r = R cosh t outside).
  - Constructors: brentq → log-space bisection (`lax.fori_loop`) plus one implicit-function Newton step via `jax.jvp`. The Lane-Emden lookup is a log-index (980 ms → 77 ms in JAX).
  - Accuracy: Yang ~1e-12; Kaplinghat ~2e-8 typical, 5.3e-7 worst (the interpolated-table floor).
  - Speed: 10³–10⁵× faster.
- **Value change (#782):** the old line-of-sight truncation (z_max = max(500 r_s, 50 r_core)) is removed. Three references move by ~2e-6 (YANG_KAPPA_0, YANG_QUAD, KAPLINGHAT_KAPPA_0); MCR variants move up to 8e-4 within 3.5″; very large radii move a lot, where main was wrong. With the truncation restored, the difference is within main's quad tolerances.
- **Process:** run in parallel with sersic-cse-qr (#779) and piemass-e0-exact (#780) under a human-approved `coordination:` override. PR 1 and PR 2 were committed locally, rebased onto main after those merged (no conflicts), and shipped as stacked PRs (#782 contained #781's commit).
- **Validation:** `test_autogalaxy` 2244 passed / 4 skipped; `test_autolens` 1184 passed. Targeted smoke found only 1 curated script, so `autolens_workspace_test/scripts/misc/mass/dark.py` was run directly (21 PASS). Independent checks: PowerLawCore ≤ 1e-15 vs mpmath; Yang κ ≤ 3e-11 and Kaplinghat ≤ 1.7e-7 vs an untruncated mpmath projection; α equals ∫κ to ≤ 2e-8.
- **Follow-up:** the comment in `autolens_workspace_test/scripts/misc/mass/dark.py` that Kaplinghat "uses nested numerical projection" is stale.

## Original prompt

# Make the six JAX-untraceable mass profiles traceable

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Difficulty: large
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: `test_centre_behaviour.py` JAX value and gradient cases pass for all six families; NumPy vs JAX agree to a stated tolerance over r = 1e-12" ... 10 scale radii.
Review-minutes: 25
Unattended: ready
Lane: any
Issued: 2026-11-29

# Make the six JAX-untraceable mass profiles traceable

User request (verbatim): "intake an issue to fix the Six profiles can't be traced by JAX at all (IsothermalCore, PowerLawCore, KaplinghatCoredNFW*, YangSIDM*, SMBHBinary, dPIEPotentialSph) in a followup"

Follow-up to PyAutoGalaxy#769 (mass-profile-centres). The phase 1 audit (#769 comment 7247141999, section C) found these profiles raise `TracerArrayConversionError` under JAX because NumPy/scipy is called inside the deflection: `IsothermalCore`, `PowerLawCore`, `KaplinghatCoredNFW*`, `YangSIDM*`, `SMBHBinary`, `dPIEPotentialSph`. By the human's ruling (#769 comment 7247810690), mass-profile-centres phase 3 (PR 2: `draft/bug/autogalaxy/mass_profile_centres_phase3_pr2.md`) fixes their r = 0 values and documents them as NumPy-only; this task makes them traceable instead.

What to do: route each deflection (and convergence/potential where they share code) through the xp dispatch so it runs under JAX, replacing scipy special functions/quadrature with JAX-compatible equivalents. Values must match the NumPy path; `jax.grad` with respect to the centre and parameters must be finite, including at r = 0 (double-where, per the #769 convention). Remove the NumPy-only docstring notes that phase 3 adds, and flip the corresponding strict xfails in `test_autogalaxy/profiles/mass/test_centre_behaviour.py`.

Leads from the phase 3 survey (PyAutoGalaxy#771): `KaplinghatCoredNFWSph` and `YangSIDMSph` already have a JAX `radial_deflection_from` path (kaplinghat.py ~L305, yang24.py ~L218) that `deflections_yx_2d_from` does not use; it carries `max(r, 1e-8)` / `max(.., 1e-6)` clamps and a cut-off to remove when wired in. `PowerLawCore`/`IsothermalCore` loop over `scipy.integrate.quad` (power_law_core.py ~L162-179); fixed Gauss-Legendre in `xp` (as `mge.py` does) is the likely route. `SMBHBinary` (it only lacked `xp` passthrough) and `dPIEPotentialSph` became traceable in PyAutoGalaxy#772, so four families remain: `IsothermalCore`, `PowerLawCore`, `KaplinghatCoredNFW*`, `YangSIDM*`.

Ready to start: the centre work has landed (`complete/2026/11/mass-profile-centres.md`, `-p3.md`, `-p3b.md`; PyAutoGalaxy#770, #772, #775). It shipped the centre convention, the witness test, and the NumPy-only docstrings plus JAX witness skips for these four families. This task removes those notes and turns the skips back into passing JAX cases.

Witness: `test_centre_behaviour.py` JAX value and gradient cases pass for all six families; NumPy vs JAX agree to a stated tolerance over r = 1e-12" ... 10 scale radii.

<!-- formalised by the Intake (Conception) Agent on 2026-11-29 from file:/tmp/claude-1000/-home-jammy-Code-PyAutoLabs/2e178117-4431-464d-9817-017634962bbe/scratchpad/jaxtrace.md -->
