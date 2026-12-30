- completed: 2026-12-30
- library-pr: https://github.com/PyAutoLabs/PyAutoGalaxy/pull/936
- shift-issue: https://github.com/PyAutoLabs/PyAutoMind/issues/677
- pending-release: PyAutoGalaxy@https://github.com/PyAutoLabs/PyAutoGalaxy/pull/936

Cloud Growth shift of 2026-12-29. Merged on the human's command in chat ("Merge last night prs").

- **What changed:** The error for a dataset without a PSF says how to fit without blurring.

## Original prompt

# Name the no-blur kernel in the error for a fit…

Type: feature
Target: PyAutoGalaxy
Repos:
- PyAutoGalaxy
- PyAutoLens
Themes:
- psf
Difficulty: small
Autonomy: safe
Priority: low
Status: formalised
Consequence: notify
Witness: the error for a linear light profile or pixelization without a PSF names `Convolver.no_blur(pixel_scales=...)`.
Review-minutes: 2
Unattended: ready
Lane: any

Since PyAutoGalaxy#931 and PyAutoLens#991, an imaging fit without a PSF stops with a clear error if the model has a linear light profile or a pixelization. The human ruled on 28 December 2026 that these need no support, because a 3 x 3 kernel that does not blur can be used.

The error does not say how. Add that `Convolver.no_blur(pixel_scales=...)` makes this kernel. It works with both.

Source: cloud Growth shift of 2026-12-27 (PyAutoMind#670).

<!-- formalised by the Intake (Conception) Agent on 2026-12-28 from file:/tmp/claude-0/s/430080212897/scratchpad/file2/no_blur_hint.md -->
