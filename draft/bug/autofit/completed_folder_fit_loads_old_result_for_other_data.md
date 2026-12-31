# A completed fit rerun with other data under the same name loads the old result without a message

Type: bug
Target: autofit
Repos:
- PyAutoFit
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: rerunning a completed folder fit under the same name with other data gives a message that names the folder, or the reason for not giving one is documented.
Review-minutes: 4
Unattended: needs-decision
Lane: any
Filed: 2026-12-31

The identifier of a fit does not include its data. A completed folder fit which is rerun with other data under the same name therefore returns the result of the first data, without a message. This is so on `main`, and PyAutoFit#1921 does not change it. That PR makes *stopped* fits refuse other data, for one or two likelihood calls when they resume.

**A human decides first:** warn, raise an error, or leave it. A check on every completed fit costs a likelihood call each time a finished pipeline is rerun. With JAX that includes a compilation.

Source: cloud shift 2026-12-31-pm, work on PyAutoFit#1921.
