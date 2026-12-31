# SersicCore has two default values of radius_break

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
Difficulty: small
Autonomy: supervised
Priority: low
Status: formalised
Consequence: judge
Witness: `radius_break` has one default in `lp`, `lp_linear`, `lmp` and the spherical classes, or the docstrings say why it differs.
Review-minutes: 3
Unattended: needs-decision
Lane: any
Filed: 2026-12-31

The default `radius_break` of `SersicCore` is 0.025 in `lp` and 0.01 in `lp_linear` and `lmp`; `lp.SersicCoreSph` also uses 0.01. Two profiles built with defaults therefore describe different cores.

The November refactor kept the difference on purpose, so that no result changed.

**A human decides first:** use one value (which changes results of fits that rely on the default), or keep both and document it.

Source: cloud shift 2026-12-31-pm, work on PyAutoGalaxy#939.
