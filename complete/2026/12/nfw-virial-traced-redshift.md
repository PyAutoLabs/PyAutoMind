# NFWVirialMassConcSph under JAX when only a redshift is free

Merged PyAutoGalaxy#918 at 273ddaa1. Closes PyAutoGalaxy#915.
kappa_s_and_scale_radius passes all five inputs to xp_from, so a free redshift with a fixed mass and concentration no longer raises a tracer error. It was an error, never a wrong number, and NumPy results are unchanged. A test covers the value and gradient of each input by itself. The related Ludlow and Duffy limits are filed separately.

- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/918

## Original prompt

# `NFWVirialMassConcSph` fails under JAX when only a redshift is free

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Issued: 2026-12-24
Issue: https://github.com/PyAutoLabs/PyAutoGalaxy/issues/915
Consequence: judge
Witness: A named test jits and differentiates `kappa_s_and_scale_radius` over each input by itself and matches NumPy. The two redshift cases fail before the fix.
Review-minutes: 9
Unattended: ready
Lane: any

`kappa_s_and_scale_radius` in `autogalaxy/profiles/mass/dark/nfw_virial_mass_conc.py` chooses NumPy or JAX from the mass and concentration only. `xp_from` says to pass every parameter, because any one can be the traced one. Confirmed on 2026-12-24 with jax 0.12.2: jitting over `redshift_object` raises `TracerArrayConversionError`, and over `redshift_source` raises `ConcretizationTypeError`, when the mass and concentration are fixed. It is an error, not a wrong number. `virial_overdens` alone already works.

Fix: pass all five inputs to `xp_from`. NumPy values must not change.

Not part of this task: the Ludlow and Duffy helpers in `mcr_util.py` have related limits, filed separately. Found by a Remodelling (architecture orchestrator) review; the human asked for it in chat on 2026-12-24 ("Do them all").

<!-- formalised by the Intake (Conception) Agent on 2026-12-24 from file:/tmp/claude-0/s/849531692707/scratchpad/nfw_bug.md -->
