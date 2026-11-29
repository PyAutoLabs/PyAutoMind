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

Follow-up to PyAutoGalaxy#769 (mass-profile-centres). The phase 1 audit (#769 comment 7247141999, section C) found these profiles raise `TracerArrayConversionError` under JAX because NumPy/scipy is called inside the deflection: `IsothermalCore`, `PowerLawCore`, `KaplinghatCoredNFW*`, `YangSIDM*`, `SMBHBinary`, `dPIEPotentialSph`. By the human's ruling (#769 comment 7247810690), #769 phase 3 fixes their r = 0 values and documents them as NumPy-only; this task makes them traceable instead.

What to do: route each deflection (and convergence/potential where they share code) through the xp dispatch so it runs under JAX, replacing scipy special functions/quadrature with JAX-compatible equivalents. Values must match the NumPy path; `jax.grad` with respect to the centre and parameters must be finite, including at r = 0 (double-where, per the #769 convention). Remove the NumPy-only docstring notes #769 adds, and flip the corresponding strict xfails in `test_autogalaxy/profiles/mass/test_centre_behaviour.py`.

Depends on #769 landing first (it owns the centre convention, the witness test and the NumPy-only notes).

Witness: `test_centre_behaviour.py` JAX value and gradient cases pass for all six families; NumPy vs JAX agree to a stated tolerance over r = 1e-12" ... 10 scale radii.

<!-- formalised by the Intake (Conception) Agent on 2026-11-29 from file:/tmp/claude-1000/-home-jammy-Code-PyAutoLabs/2e178117-4431-464d-9817-017634962bbe/scratchpad/jaxtrace.md -->
