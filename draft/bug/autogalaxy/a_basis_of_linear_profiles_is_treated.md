# A Basis of linear profiles is treated as operated if its first one is

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Difficulty: small
Autonomy: supervised
Priority: low
Status: formalised
Consequence: judge
Witness: a `Basis` of one `lp_linear` and one `lp_linear_operated` profile gives the same fit in either order, and convolves only the first of the two.
Review-minutes: 5
Unattended: ready
Lane: any

`LightProfileLinearObjFuncList.operated_mapping_matrix_override` (`profiles/light/linear/abstract.py`) looks only at `light_profile_list[0]`. In a `Basis` which mixes `lp_linear` and `lp_linear_operated` profiles, either all of them are convolved with the PSF or none is, depending on the order.

Found by reading the code, not run. First confirm it with a test.

Source: review of PyAutoLabs/PyAutoLens#987, 2026-12-30.

<!-- formalised by the Intake (Conception) Agent on 2026-12-30 from file:/tmp/claude-0/s/601563151859/scratchpad/bugs/mix.md -->
