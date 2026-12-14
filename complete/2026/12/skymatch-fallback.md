Sky matching silently fell back to globalmin; now pinned and loud.

stsci.skypac <=1.0.12 (latest; its main the same) calls `SphericalPolygon.iter_polygons_flat()`,
removed in spherical_geometry 1.4.0. drizzlepac caught the AttributeError and ran `globalmin` in
place of `globalmin+match` for every ACS/WFC, WFC3/UVIS and WFC3/IR reduction. The `hst` extra
now pins `spherical_geometry>=1.3.5,<1.4` and `tweakwcs>=0.8.7,<0.9.1` (tweakwcs 0.9.1+ needs 1.4;
the human approved the cap). `autoreduce/drizzle/sky_check.py` raises `SkyMatchFallbackError` on a
fallback, and `reduction.json` records `drizzle.sky` (method configured and used). `~/venv/PyAuto313`
moved spherical_geometry 1.4.0 -> 1.3.5 and tweakwcs 0.9.3 -> 0.9.0; pip check unchanged.

Witness: before the pin the library stops with the new error. After it, slacs1430+4105 F160W
matches (offsets c3q 0.0946, c5q 0.0128, c6q 0.0109, cbq 0 e-/s), and slacs0946 F814W runs with no
fallback. Star tests: bright-half held-out chi2 median 339 -> 14.4, but star selection changed
(16 -> 13 stars), so not like for like. 650 tests pass. Every new HST mosaic differs slightly from
older ones.

Shipped through Heart STALE (PyAutoReduce not yet monitored) with the human's OK, after a Heart RED
override at the start_dev door (RED not in PyAutoReduce). Follow-up: PyAutoDNA pin record,
`draft/maintenance/pyautodna/record_spherical_geometry_tweakwcs_pin_for_skymatch.md`.

- issue: https://github.com/PyAutoLabs/PyAutoReduce/issues/127
- library-pr: https://github.com/PyAutoLabs/PyAutoReduce/pull/128

## Original prompt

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
