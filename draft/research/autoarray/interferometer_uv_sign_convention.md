# Interferometer uv sign convention: PyAutoLens images are mirrored relative to CASA (decide and test one convention)

Type: research
Target: autoarray
Repos:
- PyAutoArray
- autolens_workspace
Themes:
- interferometer
- sky-orientation
Difficulty: medium
Autonomy: supervised
Priority: medium
user-facing: true
Community: https://github.com/PyAutoLabs/.github/discussions/47
Consequence: decision
Witness: A known-answer test with a point source at a known RA/Dec offset, using TMS-convention visibilities exported from a real MeasurementSet, puts the dirty-image peak north and east-left, matching the tclean image. The convention is documented in the transformer docstring and casa_reduction.py.
Review-minutes: 5
Filed: 2026-12-03
Blocked-on: reporter answers in discussions/47 (export tool, which axis flips); human decision on the frame change

## Finding (verified on 2026.12.3.1)

- Forward transform: V = Σ I exp(-2πi(u·x + v·y)), with x the column coordinate drawn to the right (PyAutoArray `operators/transformer_util.py:33-40`). The NUFFT matches (`transformer.py:340-350`), and the adjoint uses +2πi. The DFT, NUFFT, dirty image and model plots are mutually consistent: a point at (+1.0", +0.5") gives a dirty peak at (+1.0, +0.5), drawn in the top half.
- The radio (TMS) convention pairs +u with l (east), drawn to the LEFT. So TMS-convention data appear mirrored east-west in PyAutoLens. Conjugated data (MS ant1-ant2 baselines versus MIRIAD/pyuvdata) rotate that by 180°, giving a pure north-south flip, which matches the report.
- `autolens_workspace/scripts/interferometer/casa_reduction.py:278-308` exports MS `UVW`/`DATA` with no sign handling; its troubleshooting section (`:435-438`) already mentions "upside-down".
- Hypothesis, not yet confirmed: the reporter's flip comes from the MS export convention. This needs one real MS compared with tclean.

## To decide

Adopt +y north, +x west (east-left, as for imaging): l = -x in the transform, or a negate-u / conjugate option at load time. The DFT phase, the NUFFT sign, and the sparse-operator / w-tilde code must all change together. This moves fitted centres and angles for existing interferometer users, so it needs a release note. Coordinate with the library phases of the sky-orientation epic (euclid#115, Mind `draft/research/libraries/plus_y_north_at_fits_load.md`).
