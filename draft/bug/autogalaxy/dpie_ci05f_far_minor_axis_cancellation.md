# dPIE _ci05f loses digits far out along the minor axis at high ellipticity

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
Witness: Elliptical `dPIEMassB0` / `dPIEMass` deflections agree with mpmath to <= 5e-15 relative at |ell_comps| up to 0.9, out to r = 1e4 x rs along the minor axis; elsewhere unchanged beyond round-off.
Review-minutes: 10
Unattended: never
Related: PyAutoGalaxy#829 (Chameleon worker found and fixed the same cancellation there), #820
Filed: 2026-12-02
Lane: any

## What is wrong

`_ci05f` (#820) takes the dPIE difference through the arctanh identity. Far out along the minor axis at large ellipticity, its denominator 1 - e^2 zy_a zy_b tends to q^2 and cancels. The Chameleon worker measured the same form at 1.4e-13 relative at |e| = 0.9, r = 316 c1, and fixed it in Chameleon's own `_pie_difference` (#829): it forms the denominator as q^2 + e^2[(1 - |za|) + |za|(1 - |zb|)], with 1 - |z| = q^2[(s^2 + x^2)/(psi + |y|) + s]/(psi + q^2 s), giving 3.2e-15. The dPIE file was not touched there.

## Fix to consider

Apply the same denominator form in `_ci05f`, or have both use one shared helper.
