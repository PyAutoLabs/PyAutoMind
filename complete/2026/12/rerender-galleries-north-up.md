Both galleries are re-rendered with the released stack (autolens 2026.12.14.1; the manifests previously recorded 2026.8.17.1).

Why `render.yml` never fired on a release: nothing sent its `repository_dispatch`. The sender is PyAutoLabs/PyAutoHands#354 (task release-viz-dispatch).

The tracked simulated datasets were written by older versions with no WCS and no PYROWS card. The north-up default refused them, and the interferometer visibilities no longer matched the MeasurementSet uv convention of 2026.12.12.1 (the fit showed ±25σ structured residuals). They were re-simulated through `scripts/misc/simulators/` (now carrying PYROWS=NATIVE), and every producer passes. Interferometer figures show the north–south fix, Jy units and a meaningful dirty S/N map; imaging figures change only by noise realisation and plot updates since August. The human reviewed every changed figure (97) on 2026-12-14. autofit_visualization and autocti_visualization are unaffected (no sky images; PyAutoCTI pins native).

PyAutoEyes picks up the new manifests on its nightly refresh.

## Original prompt

# Re-render the visualization galleries for the north-up release (2026.12.14.1), and fix the release trigger

Type: maintenance
Target: autolens_visualization
Repos:
- autolens_visualization
- autogalaxy_visualization
- PyAutoEyes
Themes:
- visualization
- sky-orientation
Difficulty: small
Autonomy: supervised
Priority: medium
Status: formalised
Consequence: judge
Lane: any
Epic: north-up-imaging-staged (left over at the epic's close, 2026-12-14; record `complete/2026/12/north-up-imaging-staged.md`)
Filed: 2026-12-14
Issued: 2026-12-14
Witness: both galleries' `gallery/viz_manifest.yaml` record the 2026.12.14.1 (or later) stack, every figure is re-rendered, imaging figures show the north-up layout and interferometer figures the north-south fix of 2026.12.12.1, and PyAutoEyes' board shows the new set; a note says why `render.yml` stopped firing on releases and the fix.

## Why

The north-up default (2026.12.14.1) and the interferometer uv fix (2026.12.12.1, PyAutoArray#735) change how images are oriented. Piece B promised "the usual Eyes re-render". `render.yml` in autolens_visualization and autogalaxy_visualization is meant to re-render on every PyAutoLens release, but its last runs were 2026-10-23 (manual dispatch). Neither 2026.12.12.1 nor 2026.12.14.1 triggered it.

## Steps

1. Find why `render.yml` did not run on the November and December releases: the trigger event, the dispatch from PyAutoHands' release workflow, or token permissions. Fix it, or record why it is manual now.
2. Re-render both galleries with the released stack, through `/eyes`: the Eyes conductor, the gallery harness, scratch review in `$PYAUTO_EYES_SCRATCH`.
3. Review the changed figures with the human. Expect flips of the imaging figures for real-data domains (simulated ones are unchanged, `PYROWS`), and of the interferometer domains. Then commit through each repo's PR flow.
4. Check that PyAutoEyes refreshed (`eyes-refresh`).

autofit_visualization and autocti_visualization have no sky images: check, and skip them if unaffected.
