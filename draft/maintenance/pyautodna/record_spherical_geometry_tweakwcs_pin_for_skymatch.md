# Record the spherical_geometry / tweakwcs pin for PyAutoReduce sky matching in PyAutoDNA

Type: maintenance
Target: PyAutoDNA
Repos:
- PyAutoDNA
Themes:
- dependencies
- reduce
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: PyAutoDNA's stack specification names both pins with their reason and the lift condition, and its environment inventory shows ~/venv/PyAuto313 at spherical_geometry 1.3.5 / tweakwcs 0.9.0.
Epic: data-reduction
Filed: 2026-12-14

PyAutoReduce#128 (issue #127) pins `spherical_geometry>=1.3.5,<1.4` and `tweakwcs>=0.8.7,<0.9.1`
in its `hst` extra: stsci.skypac <=1.0.12 (latest, and its main as of 2026-12) calls
`SphericalPolygon.iter_polygons_flat()`, removed in spherical_geometry 1.4.0, so drizzlepac silently
swapped `globalmin+match` for `globalmin`; tweakwcs >=0.9.1 requires spherical_geometry>=1.4.
`~/venv/PyAuto313` was moved 1.4.0 -> 1.3.5 and 0.9.3 -> 0.9.0 on 2026-12-14 (human-approved).

Record the pins, the reason and the lift condition (a skypac release that no longer calls the
method) in PyAutoDNA's support rationale, and check other environments (PyAutoGPU venv, RAL
install, any JWST environment with the jwst package, which may need tweakwcs >=0.9.1).
