- completed: 2026-12-28
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/671

Retired on 2026-12-28 on the human's "yes" in chat (question 4 of PyAutoMind#671). No work was done.

It was a placeholder: it says that the IC50 fits with DynestyStatic are slow, and states no search, tolerance or runtime to reach. Faster IC50 fits by exact factors are in `draft/feature/autofit/use_the_exact_ep_factors_in_a.md`.

## Original prompt

# The project @z_projects/ic50_workspace is our IC50 use case which we

Type: feature
Target: PyAutoFit
Themes:
- graphical-ep
- samplers
Difficulty: medium
Autonomy: safe
Priority: normal
Status: formalised
Consequence: judge
Witness: none — placeholder prompt ("IC50 fits use DynestyStatic, which is slow"); no target search, tolerance or runtime is stated, so no claim settles it.
Review-minutes: 20
Unattended: ready
Lane: any
Epic: graphical-ep
Phase: 4
Filed: 2026-05-18 (backfilled from git)

The project @z_projects/ic50_workspace is our IC50  use case which we are now aiming to scale up the EP framework
to the IC50 use case.

Currently, all IC50 fits use DynestyStatic, which is slow because its nested sampling and unecessarily
complicated given its fitting a simple 3 parameter model.

<!-- formalised retroactively by the Intake (Conception) Agent on 2026-07-08 -->
