# Standard shapelets have no prior config: a model of one has nothing to fit, and says so late

Type: bug
Target: autogalaxy
Repos:
- PyAutoGalaxy
Difficulty: small
Autonomy: supervised
Priority: low
Status: draft
Consequence: judge
Witness: af.Model of each public ag.lp.Shapelet* class either has the free parameters of its linear twin plus intensity, or raises an error naming the missing config when it is made.
Review-minutes: 5
Unattended: ready
Lane: any
Filed: 2026-12-31

Found by the Homeostasis shift 2026-12-31-pm2.

`af.Model(ag.lp.ShapeletPolar)`, and the Cartesian, Exponential and `Sph` classes, have `prior_count` 0: `intensity` and `beta` hold a `ConfigException`, and `centre` and `ell_comps` have no priors. No error is raised when the model is made. The linear twins have 3 or 5 free parameters. `autogalaxy/config/priors/light/linear/shapelets/` exists; there is no `standard/shapelets/`.

The workspaces only use the standard classes as fixed profiles (read with a search, `scripts/imaging/features/shapelets/fit.py`), so nobody may have met it.

**For the human.** Add the prior files, or state that standard shapelets are not for fitting (a decomposition with free intensities is slow, which may be why).
