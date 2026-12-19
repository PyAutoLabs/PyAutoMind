- pending-release: PyAutoFit@https://github.com/PyAutoLabs/PyAutoFit/pull/1882

EP moments projection no longer refuses a scale variable whose message is a Uniform or LogUniform
`TransformedMessage`.

`_OuterAxis` mapped the scale support (0, ∞) through `message._transform`; for these priors
`_transform(∞)` is NaN, `nan_to_num` made it -∞ and the window came out empty (BAD_PROJECTION).
`_scale_base_support` (`autofit/graphical/laplace/moments.py`) now maps the ends of the base support to
physical space and cuts only the end whose physical value lies outside the scale support. A range
straddling zero keeps its positive part; one wholly below zero is still BAD_PROJECTION.

Witness as amended by the human (Q64): SUCCESS at the default `n_quadrature` (64, unchanged), and
base-space moments of the scale match `scipy.integrate.quad` to 1e-6 at `n_quadrature` >= 128 — U(0,20)
4.8e-10 at 128, LogUniform(0.1,100) 3.4e-8 at 128. The new test fails on main. `test_autofit/graphical/`
466 passed; targeted smoke import check PASS; independent review CLEAN (every existing caller gets the
same window). CI green. Merged by the human's /prm, 2026-12-19 (Consequence judge).

- issue: https://github.com/PyAutoLabs/PyAutoFit/issues/1878
- library-pr: https://github.com/PyAutoLabs/PyAutoFit/pull/1882

## Original prompt

# EP moments projection refuses a scale variable with a Uniform or LogUniform prior

Type: bug
Target: PyAutoFit
Repos:
- PyAutoFit
Themes:
- graphical-ep
Difficulty: small
Autonomy: supervised
Priority: normal
Status: draft
Consequence: judge
Witness: a unit test in `test_moment_projection.py` with a hierarchical scale whose cavity is a `UniformPrior(0, 20)` or `LogUniformPrior(0.1, 100)` message returns SUCCESS from `LaplaceOptimiser(projection="moments")`, and its tilted moments of the scale (in base space) match `scipy.integrate.quad` to 1e-6 at `n_quadrature` >= 128, with SUCCESS at the default `n_quadrature` (Q64).
Review-minutes: 10
Unattended: ready
Issued: 2026-12-18
Verified: 2026-12-18 c777c191 (PyAutoFit)
Lane: any
Epic: graphical-ep
Filed: 2026-12-17
Parent: PyAutoFit#1876 (found by its independent review; already on main)

## What happens

A scale variable (`scale_variables` of a hierarchical factor) whose message is a Uniform or LogUniform `TransformedMessage` always gets BAD_PROJECTION: "cavity window of <name> lies outside its support". It happens identically on main before PyAutoFit#1876.

## Cause

`_OuterAxis.__init__` (`autofit/graphical/laplace/moments.py`, the `is_scale` branch) maps the positive half-line through `message._transform`. For these priors, `_transform(inf)` is NaN, which `nan_to_num` turns into -inf, so the base-space upper limit becomes -inf and the window is empty.

## Fix direction

Map only the finite end of the scale support, or clip the transformed ends to the base message's own support. A Uniform or LogUniform prior already keeps the value positive.

## Answers from the human
- Q64 (2026-12-18, shift 2026-12-18-am question on PyAutoFit#1878): (a) Amend the Witness to: moments match scipy quad to 1e-6 at n_quadrature >= 128, and SUCCESS at the default n_quadrature. Ship the branch as it is; the default stays 64. https://github.com/PyAutoLabs/PyAutoFit/issues/1878#issuecomment-7838660955
