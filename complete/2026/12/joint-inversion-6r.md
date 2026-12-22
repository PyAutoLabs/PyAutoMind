Research item 6r of the joint inversion epic: should `AnalysisImaging` become the one-dataset case of `AnalysisImagingJoint`?

- DECISION (human, in chat 2026-12-22): no, keep both classes.
- Write-up: https://github.com/PyAutoLabs/PyAutoArray/issues/733#issuecomment-7970147626
- Why: the Analysis classes share 72 of the 253 single-dataset code lines; merging would change model paths, search identifiers and output names. One dataset gives the same likelihood through either class, and the existing test of that guards against drift.
- No implementation prompt. Sharing the common lines through helper functions is worth doing only when that code is next edited.

## Original prompt

# Joint inversion research: AnalysisImaging as the N = 1 joint case

Type: research
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
- PyAutoLens
Difficulty: small
Autonomy: supervised
Priority: low
Status: formalised
Epic: joint-inversion
Phase: 6r
Consequence: judge
Witness: a written decision (do it or not), with rationale, posted on the joint-inversion epic issue and signed off by the human; if "do it", a phased implementation prompt filed in the epic.
Review-minutes: 9
Unattended: never
Depends-on: joint-inversion phase 6 shipped (the Analysis classes stop changing then)
Lane: any

A research task in the `joint-inversion` epic (`draft/feature/autoarray/joint_inversion_epic.md`). Start it only once the joint implementation is ready: the Analysis classes stop changing after phase 6 (multi-wavelength wiring), so do not start before phase 6 has shipped. The outcome is a decision on whether to do it, not an implementation.

## Background

PyAutoGalaxy PR #893 (phase 2a) added `FitImagingJoint`, `AnalysisImagingJoint`, `ResultImagingJoint` and `VisualizerImagingJoint`, and phase 2b adds the lensing versions. In chat on 2026-12-19 the human asked whether these Joint classes should instead be folded into the existing classes (`FitImaging`, `Inversion`) taking lists of datasets, with an API that hides the lists for a single dataset.

The answer given then: keep `FitImaging` and `Inversion` single-dataset. `FitImagingJoint` already composes one `FitImaging` per dataset and `aa.JointInversion` composes their inversions, so list-valued Fit/Inversion classes would move code rather than remove it, make attributes change type with N (an `Array2D` for one dataset, a list for many), put list machinery on every single-dataset fit and JAX trace, and rule out mixed dataset types. The one place the idea may pay is the Analysis layer: `AnalysisImagingJoint` probably overlaps `AnalysisImaging` (setup resolution, `save_attributes`, pytree registration), so the single-dataset Analysis could become the N = 1 case of the joint one, with users never seeing a list.

## Questions to answer

1. How much do `AnalysisImaging` / `AnalysisImagingJoint` (and the PyAutoLens pair) actually overlap? Measure it; the chat estimate was not measured.
2. What would `AnalysisImaging` as the N = 1 case cost: result type, aggregator and database scrapes, visualizer output layout, `save_attributes` files, JAX compile and call time, user-facing API?
3. Does the existing N = 1 witness (joint equals single to 0.0) make the change safe enough?
4. Same question for `Result` and the visualizer, briefly.
5. Recommendation: do it, do part of it, or keep the Joint classes as they are.

<!-- formalised by the Intake (Conception) Agent on 2026-12-19 from file:/tmp/claude-1000/-home-jammy-Code-PyAutoLabs/49166738-1088-401b-9b98-a97837e4ca00/scratchpad/intake.md -->
