# Sky matching is broken: every globalmin+match drizzle silently runs globalmin

Type: bug
Target: PyAutoReduce
Repos:
- PyAutoReduce
Themes:
- reduce
- dependencies
Difficulty: small
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: a globalmin+match drizzle of the slacs1430+4105 F160W exposures logs no "Reverting sky computation", matches the four exposures (c3q's extra ~0.09 e-/s removed), and a test fails if the match step falls back.
Epic: data-reduction
Filed: 2026-12-14
Issued: 2026-12-14
Issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/127

Found during data-reduction slice 6b (PyAutoReduce#125). In ~/venv/PyAuto313, stsci.skypac 1.0.12
`skymatch.py:1332,1350,1352` calls `SphericalPolygon.iter_polygons_flat()`, which spherical_geometry
1.4.0 does not have (checked: `hasattr` is False). drizzlepac 3.11.0 catches the AttributeError, logs
"Reverting sky computation" and runs `globalmin`, so every reduction configured `globalmin+match`
(ACS/WFC, WFC3/UVIS, WFC3/IR adapters) subtracts one common sky. On slacs1430 F160W c3q's extra
~0.09 e-/s stays in the mosaic as residual pedestal (the noise model absorbs it).

Do: pin a compatible spherical_geometry / upgrade skypac (record in PyAutoDNA if a pin), make the
fallback loud (fail or warn into reduction.json), and add a test. Evidence: 6b witness logs
`scratchpad/witness/mech/` of that session (ad_run1.log, full1.out, run1.out).
