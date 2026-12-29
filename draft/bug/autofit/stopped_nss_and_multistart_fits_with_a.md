# Stopped NSS and MultiStart fits with a database start again

Type: bug
Target: PyAutoFit
Repos:
- PyAutoFit
Themes:
- database
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: a stopped NSS fit and a stopped MultiStart fit with a database `session` make fewer likelihood calls when they are run again than new fits.
Review-minutes: 5
Unattended: ready
Lane: any

A fit with a database `session` which is stopped and run again starts from the beginning with NSS and MultiStart, although the same fit in a folder resumes. No result is wrong, only the time is lost.

PyAutoLabs/PyAutoFit#1919 fixed the same fault for `DynestyStatic`; follow that solution.

Source: cloud Growth shift of 2026-12-29.

<!-- formalised by the Intake (Conception) Agent on 2026-12-29 from file:/home/user/shift/mind/c.md -->
