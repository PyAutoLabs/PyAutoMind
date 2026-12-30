- completed: 2026-12-30
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/935
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/675
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/935

Cloud Growth shift of 2026-12-29. Merged on the human's command in chat ("Merge last night prs").

- **What changed:** Fits written to a database store their adapt images.

## Original prompt

# Fits with a database session do not store their adapt images

Type: bug
Target: PyAutoGalaxy
Repos:
- PyAutoFit
- PyAutoGalaxy
- PyAutoLens
Themes:
- database
- adapt-images
Difficulty: medium
Autonomy: supervised
Priority: normal
Status: formalised
Consequence: judge
Witness: an imaging fit with adapt images written with `session=...` gives the same `FitImagingAgg` evidence as the same fit loaded from its output folder.
Review-minutes: 5
Unattended: ready
Lane: any

A fit written with `session=...` does not store its adapt images, so an aggregator cannot rebuild a fit whose mesh or regularization needs them. The same fit loaded from its output folder has them. This is so for single fits on `main`, and for graph fits since PyAutoFit#1903.

Source: cloud Growth shift of 2026-12-27 (PyAutoMind#670).

<!-- formalised by the Intake (Conception) Agent on 2026-12-28 from file:/tmp/claude-0/s/430080212897/scratchpad/file2/session_adapt.md -->
