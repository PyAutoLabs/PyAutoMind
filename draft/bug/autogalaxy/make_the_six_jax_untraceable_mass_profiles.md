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

# Make the six JAX-untraceable mass profiles traceable

User request (verbatim): "intake an issue to fix the Six profiles can't be traced by JAX at all (IsothermalCore, PowerLawCore, KaplinghatCoredNFW*, YangSIDM*, SMBHBinary, dPIEPotentialSph) in a followup"

Follow-up to PyAutoGalaxy#769 (mass-profile-centres). The phase 1 audit (#769 comment 7247141999, section C) found these profiles raise `TracerArrayConversionError` under JAX because NumPy/scipy is called inside the deflection: `IsothermalCore`, `PowerLawCore`, `KaplinghatCoredNFW*`, `YangSIDM*`, `SMBHBinary`, `dPIEPotentialSph`. By the human's ruling (#769 comment 7247810690), mass-profile-centres phase 3 (PR 2: `draft/bug/autogalaxy/mass_profile_centres_phase3_pr2.md`) fixes their r = 0 values and documents them as NumPy-only; this task makes them traceable instead.

What to do: route each deflection (and convergence/potential where they share code) through the xp dispatch so it runs under JAX, replacing scipy special functions/quadrature with JAX-compatible equivalents. Values must match the NumPy path; `jax.grad` with respect to the centre and parameters must be finite, including at r = 0 (double-where, per the #769 convention). Remove the NumPy-only docstring notes that phase 3 adds, and flip the corresponding strict xfails in `test_autogalaxy/profiles/mass/test_centre_behaviour.py`.

Leads from the phase 3 survey (PyAutoGalaxy#771): `KaplinghatCoredNFWSph` and `YangSIDMSph` already have a JAX `radial_deflection_from` path (kaplinghat.py ~L305, yang24.py ~L218) that `deflections_yx_2d_from` does not use; it carries `max(r, 1e-8)` / `max(.., 1e-6)` clamps and a cut-off to remove when wired in. `PowerLawCore`/`IsothermalCore` loop over `scipy.integrate.quad` (power_law_core.py ~L162-179); fixed Gauss-Legendre in `xp` (as `mge.py` does) is the likely route. `SMBHBinary` (it only lacked `xp` passthrough) and `dPIEPotentialSph` became traceable in PyAutoGalaxy#772, so four families remain: `IsothermalCore`, `PowerLawCore`, `KaplinghatCoredNFW*`, `YangSIDM*`.

Depends on `draft/bug/autogalaxy/mass_profile_centres_phase3_pr2.md` landing first. Phases 1–2 (`complete/2026/11/mass-profile-centres.md`, PyAutoGalaxy#770) and phase 3 PR 1 (`complete/2026/11/mass-profile-centres-p3.md`, PyAutoGalaxy#772) shipped the centre convention, the witness test and the SMBHBinary/dPIEPotentialSph traceability. PR 2 adds the NumPy-only notes and JAX witness skips that this task removes.

Witness: `test_centre_behaviour.py` JAX value and gradient cases pass for all six families; NumPy vs JAX agree to a stated tolerance over r = 1e-12" ... 10 scale radii.

<!-- formalised by the Intake (Conception) Agent on 2026-11-29 from file:/tmp/claude-1000/-home-jammy-Code-PyAutoLabs/2e178117-4431-464d-9817-017634962bbe/scratchpad/jaxtrace.md -->
