Research for +y north at FITS load (PyAutoArray#737). Comparing options A, B and C, the human chose A, staged (2026-12-11). This became the epic `complete/2026/12/north-up-imaging-staged.md`, which shipped the north-up default in 2026.12.14.1. Evidence is in Science/scratch/plus_y_north_research_2026-12/.

## Original prompt

# Should PyAutoArray flip FITS rows at load so +y is north? (after Euclid DR1)

Type: research
Target: libraries
Repos:
- @PyAutoArray
- @PyAutoGalaxy
- @PyAutoLens
- autolens_workspace
- autogalaxy_workspace
- HowToLens
- HowToGalaxy
Themes:
- release
Difficulty: large
Autonomy: supervised
Priority: normal
Status: active
Issued: 2026-12-11
Consequence: judge
Witness: A written decision (adopt / reject / adopt behind an opt-in) backed by (1) a simulated lens written to a standard north-up FITS (CD1_1<0, CD2_2>0), loaded under the current and the proposed convention, showing centre, position angle, e1/e2 and gamma_1/gamma_2 in each and the sky-frame values; (2) an inventory of everything a row flip would change for existing users (stored results, files/wcs.json, positions files, centre and angle priors, mask centres, saved simulated datasets, aggregator outputs, COOLEST export), each marked breaks / migrates / unaffected; (3) a migration and versioning plan if adopted.
Review-minutes: 15
Unattended: needs-slicing
Lane: any
Filed: 2026-10-30

Do NOT start before Euclid DR1 v1.0 ships (target ~2026-11-09). Split out of
`draft/research/euclid/sky_orientation_euclid_dr1_and_library.md` by human decision on 2026-10-30.

## Problem
PyAutoArray loads FITS with no row flip (`al.Imaging.from_fits`, util.py:1098) and maps row 0 to the top of the arcsec
grid (y = (ny/2 - 0.5 - row) * ps). For a standard north-up FITS (CD2_2 > 0, so row 0 is the southern edge) this
makes **+y = south and +x = west**. That is a mirror of the sky, not a rotation. So:
- Increasing a centre's y moves it **down** (south) on a north-up image, which users find unnatural.
- Angles measured counter-clockwise from +x in the model run clockwise on the sky, so position angles, e2 and the
  shear angle come out mirrored, not just y.
- The COOLEST interop (PyAutoGalaxy `autogalaxy/interop/coolest/conventions.py`, PyAutoLens
  `autolens/interop/coolest.py`) already ASSUMES +y is north, so it is wrong for real FITS loaded as-is.
- Inside the pipeline everything is self-consistent (PNGs draw +y at the top of the screen); the problem appears only
  against the sky or against north-up images.

This applies to essentially every user with real data, not only Euclid.

## Options to compare
- A. Flip rows at load (and the inverse at save) so +y = north and +x = west, matching the sky frame and COOLEST as
  written. Breaking for existing fits, stored results, positions files, priors and mask centres; needs versioning,
  migration and release notes. Simulated data round-trips unchanged if load and save flip together.
- B. Keep the current frame and rely on the additive sky-frame utilities, north-up display option and COOLEST
  correction delivered by the DR1 task's phase 3. No breakage; the native frame stays mirrored.
- C. A per-dataset or global opt-in (e.g. a config or `from_fits` argument) defaulting to the current behaviour, with
  a deprecation path towards A.

## Update 2026-12-11: interferometer already went north-up
- PyAutoArray#735 (merged: Array#736, Galaxy#847, Lens#920; workspace PRs autolens_workspace#742,
  autogalaxy_workspace#292 wait on the release) made interferometer data north-up, east-left (+y north, +x west) by
  negating v in every transform kernel. That is option A's frame. Evidence and the known-answer test pattern (hand-written
  sky-frame input, never a round trip) are in `complete/2026/12/interferometer-uv-sign-convention.md` and
  `test_autoarray/operators/test_uv_sign_convention.py`.
- Until imaging follows, an imaging fit and an interferometer fit of the same lens on real data report y centres and
  angles with opposite signs; the interferometer release note says so. That mismatch now weighs on the A/B/C choice.
- Human decision 2026-12-11: the imaging convention work comes straight after the interferometer task. Check whether the
  "not before Euclid DR1 v1.0" gate above still holds, and ask the human if it does.

## Notes
- Builds on the DR1 task's phase-1 conversion table (PyAutoLens native -> sky -> COOLEST -> lenstronomy -> herculens)
  and its phase-3 utilities; reuse them for the witness.
- Interacts with the workspace WCS guide (DR1 task phase 4): the guide must describe whichever convention wins.

## Decision (research done 2026-12-11; awaiting human judgment)
Recommend **A**: flip rows at load and save in the 2D image classes (Array2D/Mask2D/Grid2D.from_fits, primary beam,
native_for_fits, fits_imaging; never in Nerves `fitsable`), flip every file, keep +x west, frame card in the FITS
header with legacy detection, one breaking release with a y-mirror migration helper.
Witness: imaging chi²/N 1.022 under the right rule for both loads; interferometer (#736) fits A (1.041) not the
current frame (461.8), reversed on a pre-#736 stack (control); COOLEST export exact under A with no code change.
Inventory: 12 BREAKS / 8 MIGRATES (real-data results and companion JSONs, `pixel_coordinates_wcs_2d_from`, euclid
`sky_frame.py`, old outputs/caches). Supersedes the "KEEP the current conventions" bullet of the sky-orientation epic phase 3.
Evidence: Science/scratch/plus_y_north_research_2026-12/ (decision.md, known_answer_results.md, inventory.md,
options_evidence.md); summary on PyAutoArray#737.
Open for the human: (1) adopt A as described? (2) ship #736 alone in the next release, or hold it so imaging and
interferometer change in one release?

### Adversarial review (Astra, 2026-12-11)
BLOCKED A as first described; the frame stands (matches COOLEST, herculens default, Lenstool and #736; lenstronomy is
x-mirrored). Blockers: sdssj1011 data is already stored pre-flipped (prep.py:300-310); the writer stamp or frame card
cannot prove orientation; independent writers (fits_array, plotters, euclid simulator) bypass the save hooks; the
shapelet and light-multipole sign rule depends on the angle branch. Revised recommendation: A staged (opt-in importer
that resolves orientation, typed writers, frame in the fit identifier, numerically verified migration, default switch
later). Review: Science/scratch/plus_y_north_research_2026-12/astra_review/; summary on PyAutoArray#737.

### Human decision (2026-12-11)
**A, staged.** Target frame +y north, +x west. Stage 1 is opt-in: an import step that resolves orientation, typed
writers, the frame in the fit identifier, and a numerically verified migration. Stage 2 switches the default. The
build epic is filed as `draft/feature/autoarray/north_up_imaging_staged.md`.
