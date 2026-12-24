# Grid2DContour.hull raises NameError

Type: bug
Target: PyAutoArray
Repos:
- PyAutoArray
Themes:
- hygiene
Difficulty: small
Autonomy: supervised
Priority: low
Status: formalised
Consequence: glance
Witness: Grid2DContour.hull returns the hull of five test points, or the property is gone and nothing in the libraries refers to it.
Review-minutes: 2
Unattended: ready
Lane: any
Filed: 2026-12-24

`Grid2DContour.hull` (`@PyAutoArray/autoarray/operators/contour.py`) ends with `jnp.stack(...)`, but the file never imports `jnp`, so it always raises `NameError: name 'jnp' is not defined` once it has a hull (reproduced 2026-12-24 with five points).

No caller was found in the libraries. Check the workspaces, then either use NumPy or delete the property.

Source: cloud Growth run, 2026-12-24 (12 bugs); filed at the human's request.
