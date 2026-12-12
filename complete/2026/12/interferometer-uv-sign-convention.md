Shipped and released 2026-12-12 in **2026.12.12.1**. Human `/prm` merged both workspace PRs after the release.

- Libraries (merged 2026-12-11, released 2026.12.12.1): PyAutoArray#736, PyAutoGalaxy#847, PyAutoLens#920. The MeasurementSet uv convention is adopted, with v negated in every transform kernel, so interferometer images are no longer flipped north–south. `uv_wavelengths` stay stored exactly as a MeasurementSet holds them; `transformer_util.uv_wavelengths_sky_frame_from` converts to the image frame.
- Workspaces: autolens_workspace#742 (10240c94) and autogalaxy_workspace#292 (b154e19e), docs only: casa_reduction exports UVW unchanged. The SDP.81 new frame was checked by eye by Jammy.
- Missed test-suite repins were fixed in autolens_workspace_test#388 (task autolens-test-smoke-repins): nufft.py's independent recipe uses −v, and rectangular_dspl was repinned.

Follow-ups (not done here):
- Reply to Hannah on https://github.com/PyAutoLabs/.github/discussions/47 through `/community` (Ears).
- Imaging +y-north at FITS load (`draft/research/libraries/plus_y_north_at_fits_load.md`).

## Original prompt

# Interferometer images are flipped north-south: adopt the MeasurementSet uv convention (negate v in the library)

Type: bug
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
Witness: A known-answer test (hand-written MeasurementSet visibilities of a point at dRA +2", dDec -1.4", ported from HRSAstro/pyuvimage tests/test_sky_orientation.py) puts the peak at x~-2, y~-1.4 for the DFT, chunked DFT, NUFFT, w-tilde and sparse paths; today the y sign is wrong.
Review-minutes: 5
Filed: 2026-12-03
Issued: 2026-12-11
Issue: https://github.com/PyAutoLabs/PyAutoArray/issues/735
Unblocked: 2026-12-11 — reporter answered (raw MS UVW/DATA via pyuvimage casa_export.py, no conjugation; always a pure north-south flip); human approved the plan 2026-12-11 (own branch, same release as #724; Heart RED overridden by human).

## Settled 2026-12-11 (supersedes the hypothesis below)

- The 2026-12-03 east-west/conjugation hypothesis was wrong. Fed raw MeasurementSet (u, v) and the CASA-verified forward model V = exp[+2πi(u·dRA + v·dDec)] (Hannah's, measured on Ruby CO(7-6) 2026-08-28; pyuvimage `uvdata.V_SIGN = -1`), PyAutoArray's `image_direct_from` puts a south-east source east-left (correct) and NORTH (wrong). Negating v gives north-up, east-left. Check script: Science/scratch/community_2026-12-11_47_flip/orient_check.py.
- Decision: `uv_wavelengths` follow the MeasurementSet convention; the library negates v at every kernel through one helper in `transformer_util.py` (DFT + adjoint, chunked DFT, NUFFT `transformer.py:448-449`, `inversion_interferometer_util.py:756-757, 1004-1005, 2911`). The uv-coverage plot keeps stored (u, v).
- Workspace phase after the library: regenerate simulated interferometer datasets; document the convention in casa_reduction.py and drop its "upside-down" troubleshooting note.
- Release note: real-data interferometer fits flip the sign of y centres and angles; pyuvimage must drop V_SIGN in the same release (it uses autoarray transformers, datasets and matrix-free utils).
- Release note must also say: interferometer fits are now north-up, east-left, but imaging fits are not yet (imaging still loads FITS in the native frame; +y north at load is `draft/research/libraries/plus_y_north_at_fits_load.md`). Until imaging follows, an imaging fit and an interferometer fit of the same lens on real data report y centres and angles with opposite signs. Human decision 2026-12-11: the imaging +y-north work comes straight after this task.
- Separate: PyAutoArray#724 (dirty S/N / residual maps, HilbertSNR) stays its own task.

## Finding (verified on 2026.12.3.1)

- Forward transform: V = Σ I exp(-2πi(u·x + v·y)), with x the column coordinate drawn to the right (PyAutoArray `operators/transformer_util.py:33-40`). The NUFFT matches (`transformer.py:340-350`), and the adjoint uses +2πi. The DFT, NUFFT, dirty image and model plots are mutually consistent: a point at (+1.0", +0.5") gives a dirty peak at (+1.0, +0.5), drawn in the top half.
- The radio (TMS) convention pairs +u with l (east), drawn to the LEFT. So TMS-convention data appear mirrored east-west in PyAutoLens. Conjugated data (MS ant1-ant2 baselines versus MIRIAD/pyuvdata) rotate that by 180°, giving a pure north-south flip, which matches the report.
- `autolens_workspace/scripts/interferometer/casa_reduction.py:278-308` exports MS `UVW`/`DATA` with no sign handling; its troubleshooting section (`:435-438`) already mentions "upside-down".
- Hypothesis, not yet confirmed: the reporter's flip comes from the MS export convention. This needs one real MS compared with tclean.

## To decide

Adopt +y north, +x west (east-left, as for imaging): l = -x in the transform, or a negate-u / conjugate option at load time. The DFT phase, the NUFFT sign, and the sparse-operator / w-tilde code must all change together. This moves fitted centres and angles for existing interferometer users, so it needs a release note. Coordinate with the library phases of the sky-orientation epic (euclid#115, Mind `draft/research/libraries/plus_y_north_at_fits_load.md`).
